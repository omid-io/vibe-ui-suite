"""
vibe_core.critic — Style-Aware Design Critic Engine
Independent evaluator auditing 15 design dimensions, separating Hard Gates from Quality Scorecard.
AST-based HTML parsing via BeautifulSoup4 (falls back to regex if unavailable).
"""

import re
import json
import math
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Any, List, Tuple, Optional

from vibe_core.constants import (
    MAX_BLUR_SURFACES,
    HARD_MIN_TOUCH_PX,
    RECOMMENDED_TOUCH_PX,
    MIN_WCAG_AA_CONTRAST_NORMAL,
)

try:
    from bs4 import BeautifulSoup as _BS4
    _BS4_AVAILABLE = True
except ImportError:  # pragma: no cover
    _BS4_AVAILABLE = False
    _BS4 = None  # type: ignore

def _srgb_to_linear(c_byte: float) -> float:
    c_norm = c_byte / 255.0
    if c_norm <= 0.04045:
        return c_norm / 12.92
    return ((c_norm + 0.055) / 1.055) ** 2.4

def _oklch_to_linear_srgb(l: float, c: float, h: float) -> Tuple[float, float, float]:
    theta = math.radians(h)
    a = c * math.cos(theta)
    b = c * math.sin(theta)
    l_ = l + 0.3963377774 * a + 0.2158037573 * b
    m_ = l - 0.1055613458 * a - 0.0638541728 * b
    s_ = l - 0.0894841775 * a - 1.2914855480 * b
    r_lin = +4.0767416621 * (l_**3) - 3.3077115913 * (m_**3) + 0.2309699292 * (s_**3)
    g_lin = -1.2684380046 * (l_**3) + 2.6097574011 * (m_**3) - 0.3413193965 * (s_**3)
    b_lin = -0.0041960863 * (l_**3) - 0.7034186147 * (m_**3) + 1.7076147010 * (s_**3)
    return max(0.0, min(1.0, r_lin)), max(0.0, min(1.0, g_lin)), max(0.0, min(1.0, b_lin))

def _calculate_color_luminance(color_str: str) -> float:
    color_str = color_str.strip().lower()
    oklch_match = re.search(r"oklch\(\s*([\d.]+%?)\s+([\d.]+)\s+([\d.]+)", color_str)
    if oklch_match:
        l_str, c_str, h_str = oklch_match.groups()
        l_val = float(l_str[:-1]) / 100.0 if l_str.endswith("%") else float(l_str)
        r, g, b = _oklch_to_linear_srgb(l_val, float(c_str), float(h_str))
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    hex_match = re.search(r"#([0-9a-f]{3,8})", color_str)
    if hex_match:
        h = hex_match.group(1)
        if len(h) in (3, 4):
            h = "".join([c * 2 for c in h[:3]])
        elif len(h) >= 6:
            h = h[:6]
        r = _srgb_to_linear(int(h[0:2], 16))
        g = _srgb_to_linear(int(h[2:4], 16))
        b = _srgb_to_linear(int(h[4:6], 16))
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    return 0.5

def _calculate_contrast_ratio(lum1: float, lum2: float) -> float:
    lighter = max(lum1, lum2)
    darker = min(lum1, lum2)
    return (lighter + 0.05) / (darker + 0.05)


_CARD_STYLE_TOKEN_RE = re.compile(
    r"^(?:rounded(?:-[\w\[\]#()./%-]+)?|border(?:-[\w\[\]#()./%-]+)?|"
    r"shadow(?:-[\w\[\]#()./%-]+)?|bg-[\w\[\]#()./%-]+|"
    r"p-[\w\[\]#()./%-]+|px-[\w\[\]#()./%-]+|py-[\w\[\]#()./%-]+)$"
)


def _count_repetitive_card_groups(html_content: str) -> int:
    """Return the largest run of visually identical sibling surface cards."""
    if not _BS4_AVAILABLE:
        tags = re.findall(r"<(?:article|li|div)\b[^>]*class=[\"']([^\"']+)[\"'][^>]*>", html_content, re.IGNORECASE)
        signatures: Dict[Tuple[str, ...], int] = {}
        for raw in tags:
            signature = tuple(sorted(t for t in raw.split() if _CARD_STYLE_TOKEN_RE.match(t)))
            if any(t.startswith(("bg-", "border", "rounded", "shadow")) for t in signature) and any(t.startswith(("p-", "px-", "py-")) for t in signature):
                signatures[signature] = signatures.get(signature, 0) + 1
        return max(signatures.values(), default=0)

    soup = _BS4(html_content, "html.parser")
    largest_group = 0
    for parent in soup.find_all(True):
        groups: Dict[Tuple[str, ...], List[Any]] = {}
        for child in parent.find_all(recursive=False):
            signature = tuple(sorted(t for t in child.get("class", []) if _CARD_STYLE_TOKEN_RE.match(t)))
            has_surface = any(t.startswith(("bg-", "border", "rounded", "shadow")) for t in signature)
            has_spacing = any(t.startswith(("p-", "px-", "py-")) for t in signature)
            if has_surface and has_spacing:
                groups.setdefault(signature, []).append(child)
        for siblings in groups.values():
            if len(siblings) < 4:
                continue
            varied = any(
                child.has_attr("data-featured")
                or child.has_attr("data-card-variant")
                or any(token.startswith(("col-span-", "row-span-", "aspect-")) for token in child.get("class", []))
                for child in siblings
            )
            if not varied:
                largest_group = max(largest_group, len(siblings))
    return largest_group


def _asset_identity(value: str) -> str:
    """Normalize an asset identity; crop/width query variants remain the same asset."""
    value = (value or "").strip().strip("\"'")
    if not value:
        return ""
    return re.split(r"[?#]", value, maxsplit=1)[0].rstrip("/").lower()


def _count_duplicate_image_assets(html_content: str) -> int:
    """Count repeated asset IDs or canonical URLs, allowing explicit intentional reuse."""
    seen_ids, seen_urls = set(), set()
    duplicates = 0

    def inspect(asset_id: str, url: str) -> None:
        nonlocal duplicates
        normalized_id = str(asset_id or "").strip().lower()
        normalized_url = _asset_identity(str(url or ""))
        if (normalized_id and normalized_id in seen_ids) or (normalized_url and normalized_url in seen_urls):
            duplicates += 1
        if normalized_id:
            seen_ids.add(normalized_id)
        if normalized_url:
            seen_urls.add(normalized_url)

    if _BS4_AVAILABLE:
        soup = _BS4(html_content, "html.parser")
        for image in soup.find_all("img"):
            if image.get("data-asset-reuse") == "intentional":
                continue
            inspect(image.get("data-asset-id", ""), image.get("src", ""))
    else:
        for attrs in re.findall(r"<img\b([^>]*)>", html_content, re.IGNORECASE):
            if re.search(r"data-asset-reuse=[\"']intentional[\"']", attrs, re.IGNORECASE):
                continue
            asset_id = re.search(r"data-asset-id=[\"']([^\"']+)", attrs, re.IGNORECASE)
            src = re.search(r"src=[\"']([^\"']+)", attrs, re.IGNORECASE)
            inspect(asset_id.group(1) if asset_id else "", src.group(1) if src else "")
    return duplicates


def _has_explicit_undersized_touch_target(html_content: str) -> bool:
    """Flag explicit fixed dimensions below 44px on interactive controls."""
    if not _BS4_AVAILABLE:
        return bool(re.search(r"<button\b[^>]*class=[\"'][^\"']*\b(?:h-[1-9]|size-[1-9])\b", html_content, re.IGNORECASE))
    soup = _BS4(html_content, "html.parser")
    for element in soup.select("button, input, select, textarea, [role='button']"):
        classes = element.get("class", [])
        if any(re.match(r"min-[hw]-\[(?:4[4-9]|[5-9]\d|1\d\d)px\]", token) for token in classes):
            continue
        fixed_sizes = []
        for token in classes:
            match = re.match(r"(?:h|w|size)-([1-9]\d?)$", token)
            if match:
                fixed_sizes.append(int(match.group(1)) * 4)
            match_px = re.match(r"(?:h|w|size)-\[(\d+)px\]$", token)
            if match_px:
                fixed_sizes.append(int(match_px.group(1)))
        if fixed_sizes and min(fixed_sizes) < RECOMMENDED_TOUCH_PX:
            return True
    return False

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"

class DesignCritic:
    def __init__(self, data_dir: Optional[Path] = None):
        self.data_dir = data_dir or DATA_DIR
        self.anti_patterns = self._load_anti_patterns()

    def _load_anti_patterns(self) -> List[Dict[str, Any]]:
        path = self.data_dir / "anti-patterns.json"
        if not path.exists():
            return []
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f).get("anti_patterns", [])

    def critique(self, html_content: str, decision: Optional[Dict[str, Any]] = None, iteration: int = 1) -> Dict[str, Any]:
        """
        Conducts independent multi-pillar audit and returns CriticReport conforming to schemas/critic-report.v1.json.
        """
        decision = decision or {}
        genome = decision.get("genome", {})
        style_family = decision.get("selected_style", "clean_stripe")

        hard_gate_failures = []
        defects_ranked = []

        # 1. Hard Gate: Zero Raw Emojis
        emoji_pattern = re.compile(
            r"[\U00010000-\U0010ffff]|[\u2600-\u27bf]|[\u2300-\u23ff]|[\u2b50-\u2b55]|[\u203c-\u2049]"
        )
        # Strip script/style tags before checking content
        clean_text = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html_content, flags=re.DOTALL)
        if emoji_pattern.search(clean_text):
            hard_gate_failures.append({
                "gate": "Zero Raw Emojis",
                "message": "Found raw Unicode emoji in UI. Strict vector SVG icons are required.",
                "evidence": "Emoji codepoints detected in markup"
            })
            defects_ranked.append({
                "severity": "critical",
                "type": "raw_emoji_detected",
                "message": "Replace raw emoji with crisp SVG vector icon.",
                "suggested_patch": "Use <svg viewBox='0 0 24 24'> icon primitive."
            })

        # 2. Hard Gate: Viewport Meta Tag
        if 'name="viewport"' not in html_content:
            hard_gate_failures.append({
                "gate": "Mobile Viewport",
                "message": "Missing standard mobile viewport meta tag.",
                "evidence": "No <meta name='viewport'> tag"
            })
            defects_ranked.append({
                "severity": "critical",
                "type": "missing_viewport",
                "message": "Add mobile viewport meta tag.",
                "suggested_patch": "<meta name='viewport' content='width=device-width, initial-scale=1.0'>"
            })

        # 3. Hard Gate: Semantic Clickables (<div onclick>)
        # AST-based detection via BS4 to handle minified/malformed HTML correctly.
        if _BS4_AVAILABLE:
            soup = _BS4(html_content, "html.parser")
            div_onclick = soup.find_all("div", onclick=True)
        else:
            # Regex fallback (fragile on minified HTML, kept for zero-dep environments)
            div_onclick = re.findall(r"<div[^>]*onclick=", html_content, re.IGNORECASE)
        if div_onclick:
            hard_gate_failures.append({
                "gate": "Semantic Clickables",
                "message": f"Found {len(div_onclick)} non-semantic <div onclick> violation(s).",
                "evidence": "div onclick detected"
            })
            defects_ranked.append({
                "severity": "critical",
                "type": "non_semantic_clickable",
                "message": "Convert <div onclick> to semantic <button type='button'> or <a>.",
                "suggested_patch": "<button type='button' class='...'>"
            })

        # 4. Hard Gate: Focus Visible Rings
        if "focus-visible" not in html_content and ":focus" not in html_content:
            hard_gate_failures.append({
                "gate": "Keyboard Focus Rings",
                "message": "No focus-visible styling declared in stylesheet.",
                "evidence": "Missing :focus-visible rules"
            })
            defects_ranked.append({
                "severity": "critical",
                "type": "missing_focus_rings",
                "message": "Add focus-visible outline or ring to interactive elements.",
                "suggested_patch": "button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }"
            })

        # 5. Anti-Slop Check: Generic AI Purple Gradient
        if "from-purple-600" in html_content and "to-indigo-600" in html_content:
            defects_ranked.append({
                "severity": "high",
                "type": "generic_ai_purple_gradient",
                "message": "Detected overused generic purple/indigo AI gradient trope.",
                "suggested_patch": "Replace with domain-calibrated OKLCH surface tones or edge lighting."
            })

        # 6. Performance Budget: Backdrop Filter Blur Budget
        # Canonical policy imported from vibe_core.constants.MAX_BLUR_SURFACES
        # BS4: search inside <style> blocks + inline style attributes only, not class names.
        if _BS4_AVAILABLE:
            _soup_blur = _BS4(html_content, "html.parser") if not _BS4_AVAILABLE or "soup" not in dir() else soup
            _style_texts = " ".join(t.get_text() for t in _soup_blur.find_all("style"))
            _inline_styles = " ".join(tag.get("style", "") for tag in _soup_blur.find_all(style=True))
            _blur_target = _style_texts + " " + _inline_styles
        else:
            _blur_target = html_content
        blur_matches = re.findall(r"backdrop-blur|blur\(", _blur_target)
        if len(blur_matches) > MAX_BLUR_SURFACES:
            defects_ranked.append({
                "severity": "low",
                "type": "excessive_backdrop_blur",
                "message": f"Found {len(blur_matches)} blur layers (advisory <= {MAX_BLUR_SURFACES}).",
                "suggested_patch": "Consider consolidating secondary frosted layers only if frame drops occur."
            })

        # 7. Semantic RTL Check
        is_rtl = 'dir="rtl"' in html_content or "dir='rtl'" in html_content
        if is_rtl:
            if "<bdi" not in html_content and "unicode-bidi" not in html_content and "ltr-code" not in html_content:
                hard_gate_failures.append({
                    "gate": "Semantic RTL Isolation",
                    "message": "RTL document lacks <bdi> or unicode-bidi isolation for mixed English terms.",
                    "evidence": "No <bdi> or unicode-bidi found"
                })
                defects_ranked.append({
                    "severity": "high",
                    "type": "missing_bidi_isolation",
                    "message": "Wrap mixed-language terms or add unicode-bidi: plaintext.",
                    "suggested_patch": "body { unicode-bidi: plaintext; }"
                })
        # 8. Reduced Motion Hard Gate — Deterministic (P0 from Qwen Review)
        # RULE: Motion tokens WITHOUT @media (prefers-reduced-motion: reduce) = CRITICAL hard gate failure.
        # Rationale: CSS animations without override can cause nausea/vestibular disorder in affected users.
        MOTION_TOKEN_RE = re.compile(
            r"\btransition\s*:|animation\s*:|@keyframes\b|lenis\b|scroll-behavior\s*:\s*smooth",
            re.IGNORECASE
        )
        style_blocks_content = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", html_content, re.DOTALL | re.IGNORECASE))
        has_motion_tokens = bool(MOTION_TOKEN_RE.search(style_blocks_content))
        has_reduced_motion_override = "prefers-reduced-motion" in html_content

        if has_motion_tokens and not has_reduced_motion_override:
            hard_gate_failures.append({
                "gate": "Reduced Motion Override",
                "message": "Motion tokens (transition/animation/lenis) declared without @media (prefers-reduced-motion: reduce) override.",
                "evidence": "Risk: vestibular/nausea disorder for affected users. WCAG 2.1 SC 2.3.3 (AAA)."
            })
            defects_ranked.append({
                "severity": "critical",
                "type": "missing_reduced_motion_override",
                "message": "Add @media (prefers-reduced-motion: reduce) to neutralize all motion declarations.",
                "suggested_patch": "@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; } }"
            })

        # 9. Hard Gate: Zero Broken Internal Anchors
        # Every <a href="#id"> must resolve to an existing element with that id in the page.
        broken_anchors = []
        if _BS4_AVAILABLE:
            _soup_anchors = soup if "soup" in locals() and soup else _BS4(html_content, "html.parser")
            for a in _soup_anchors.find_all("a", href=True):
                href = a["href"].strip()
                if href.startswith("#") and len(href) > 1:
                    target_id = href[1:]
                    if not _soup_anchors.find(id=target_id):
                        broken_anchors.append(href)
        else:
            href_matches = re.findall(r'<a[^>]+href=["\']#([a-zA-Z0-9_-]+)["\']', html_content)
            for target_id in href_matches:
                if not re.search(r'id=["\']' + re.escape(target_id) + r'["\']', html_content):
                    broken_anchors.append("#" + target_id)

        if broken_anchors:
            unique_broken = sorted(list(set(broken_anchors)))
            hard_gate_failures.append({
                "gate": "Zero Broken Anchors",
                "message": f"Found {len(unique_broken)} broken anchor link(s) targeting non-existent sections: {', '.join(unique_broken)}",
                "evidence": f"Missing section IDs: {', '.join(unique_broken)}"
            })
            defects_ranked.append({
                "severity": "critical",
                "type": "broken_internal_anchors",
                "message": f"Anchor link(s) point to non-existent section IDs: {', '.join(unique_broken)}",
                "suggested_patch": "Ensure every <a href='#section'> corresponds to an element with id='section'."
            })

        # 9. Component States Matrix Check
        has_skeleton = "skeleton" in html_content.lower() or "animate-pulse" in html_content
        has_empty = "empty" in html_content.lower() or "یافت نشد" in html_content or "no records" in html_content.lower()
        has_error = "retry" in html_content.lower() or "خطا" in html_content or "error" in html_content.lower()
        state_completeness_score = 10
        if not has_skeleton:
            state_completeness_score -= 2
            defects_ranked.append({
                "severity": "low",
                "type": "missing_skeleton_state",
                "message": "No skeleton loading placeholder detected.",
                "suggested_patch": "Add skeleton state with animate-pulse for async states."
            })
        if not has_empty:
            state_completeness_score -= 3
            defects_ranked.append({
                "severity": "low",
                "type": "missing_empty_state",
                "message": "No empty state UI container detected.",
                "suggested_patch": "Add empty state with vector icon and helper text."
            })
        if not has_error:
            state_completeness_score -= 3
            defects_ranked.append({
                "severity": "medium",
                "type": "missing_error_state",
                "message": "No error and retry recovery state detected.",
                "suggested_patch": "Add error container with retry button."
            })

        # Execute configured anti-patterns instead of treating anti-patterns.json as passive documentation.
        rules_by_id = {str(rule.get("id")): rule for rule in self.anti_patterns}
        repeated_card_count = _count_repetitive_card_groups(html_content)
        duplicate_image_count = _count_duplicate_image_assets(html_content)
        tiny_touch_target = _has_explicit_undersized_touch_target(html_content)
        anti_pattern_checks = [
            ("raw_emojis", bool(emoji_pattern.search(clean_text)), "raw_emoji_detected",
             "Raw Unicode emoji used as interface iconography.",
             "Replace with a semantic SVG icon."),
            ("generic_ai_purple_gradient",
             bool(re.search(r"from-purple-600|from-indigo-500|to-indigo-600", html_content)),
             "cliche_ai_gradient",
             "Generic purple/indigo AI gradient detected without brand rationale.",
             "Use the selected brand palette and surface tokens."),
            ("homogeneous_card_fatigue", repeated_card_count >= 4,
             "homogeneous_card_fatigue",
             f"Found {repeated_card_count} visually identical sibling card surfaces without structural cadence.",
             "Recompose as an unboxed Editorial Index List, Full-Bleed sequence, or Asymmetric Split. Do not mechanically replace with Bento cards."),
            ("excessive_gpu_blur", len(blur_matches) > 2,
             "excessive_compositing_blur",
             f"Found {len(blur_matches)} blur layers; configured budget is {MAX_BLUR_SURFACES}.",
             "Reduce only excessive blur layers; preserve the selected composition."),
            ("tiny_touch_targets", tiny_touch_target,
             "substandard_touch_target",
             "An interactive control declares a fixed touch dimension below the recommended 44px.",
             "Increase the hit area to at least 44px without changing surrounding layout."),
            ("missing_focus_rings",
             bool(re.search(r"outline\s*:\s*(?:none|0)(?:\s*;|\s*})", html_content, re.IGNORECASE))
             and "focus-visible" not in html_content,
             "missing_focus_rings",
             "Interactive controls lack a visible keyboard focus treatment.",
             "Add a high-contrast :focus-visible outline."),
            ("repeated_media_assets", duplicate_image_count > 0,
             "repeated_media_assets",
             f"Detected {duplicate_image_count} repeated image asset identity/URL occurrence(s).",
             "Allocate unique media assets per visual role or omit the unavailable slot; do not disguise reuse with CSS filters or crop changes."),
        ]
        existing_types = {str(item.get("type")) for item in defects_ranked}
        for rule_id, matched, defect_type, message, remedy in anti_pattern_checks:
            if not matched or defect_type in existing_types:
                continue
            rule = rules_by_id.get(rule_id, {})
            severity = str(rule.get("severity", "medium"))
            defects_ranked.append({
                "severity": severity,
                "type": defect_type,
                "message": message,
                "suggested_patch": rule.get("remedy") or remedy,
            })
            if severity == "critical" and rule_id in {"tiny_touch_targets", "missing_focus_rings"}:
                hard_gate_failures.append({
                    "gate": rule_id,
                    "message": message,
                    "evidence": "Configured anti-pattern policy: " + rule_id,
                })

        # 10. Mathematical WCAG Contrast Evaluation
        canvas_match = re.search(r"--canvas(?:-bg)?\s*:\s*([^;]+);", html_content)
        text_match = re.search(r"--text-primary\s*:\s*([^;]+);", html_content)
        if canvas_match and text_match:
            canvas_color = canvas_match.group(1).strip()
            text_color = text_match.group(1).strip()
            lum_canvas = _calculate_color_luminance(canvas_color)
            lum_text = _calculate_color_luminance(text_color)
            contrast_val = _calculate_contrast_ratio(lum_canvas, lum_text)
            if contrast_val < MIN_WCAG_AA_CONTRAST_NORMAL:
                defects_ranked.append({
                    "severity": "high",
                    "type": "low_wcag_contrast",
                    "message": f"Mathematical contrast ratio ({contrast_val:.2f}:1) fails WCAG AA minimum ({MIN_WCAG_AA_CONTRAST_NORMAL}:1).",
                    "suggested_patch": f"Adjust lightness of text or canvas to achieve at least {MIN_WCAG_AA_CONTRAST_NORMAL}:1 contrast."
                })

        # Scorecard computation — all values derived from measurable HTML signals, no hardcoded constants.
        # Touch target policy: HARD_MIN_TOUCH_PX = 24px (WCAG 2.2 AA), RECOMMENDED_TOUCH_PX = 44px (mobile HIG)
        
        # Visual hierarchy is based on semantic headings, display scale and composition.
        # Card count, padding, borders and corner-radius tokens are not hierarchy evidence.
        heading_tags = len(re.findall(r"<h[1-3][^>]*>", html_content, re.IGNORECASE))
        has_composition_signal = bool(re.search(
            r'data-composition=["\'](?:editorial-index-list|full-bleed|asymmetric-split|dense_telemetry_hud|editorial_asymmetric_spread|conversion_stepper_funnel|creative_canvas_showcase|split_laboratory_studio|classic_structured_saas|editorial|immersive|magazine|asymmetric)[^"\']*["\']|'
            r'vibe-(?:full-bleed|editorial-index|asymmetric-split)|'
            r'(?:grid-cols-12|col-span-7|col-span-8|row-span-2|grid-template-columns|grid-column)',
            html_content,
            re.IGNORECASE
        ))
        has_display_scale = bool(re.search(
            r'text-(?:3xl|4xl|5xl|6xl|7xl|8xl)|font-size\s*:\s*(?:clamp|min|max)\s*\(',
            html_content,
            re.IGNORECASE
        ))
        visual_hierarchy = min(
            15,
            5 + min(4, heading_tags * 1.25) + (2 if has_display_scale else 0) + (3 if has_composition_signal else 0)
        )

        # Anti-Slop Distinctiveness: evidence — penalize clichéd purple/indigo gradients and sparkle icon tropes
        sparkle_count = len(re.findall(r"sparkle|lucide-sparkle|✨", html_content, re.IGNORECASE))
        has_purple_slop = "from-purple-600" in html_content or "from-indigo-500" in html_content
        
        anti_slop_distinctiveness = 15
        if has_purple_slop:
            anti_slop_distinctiveness -= 5
            defects_ranked.append({
                "severity": "medium",
                "type": "cliche_ai_gradient",
                "message": "Generic purple/indigo AI gradient detected. Use brand-calibrated OKLCH color palettes.",
                "suggested_patch": "Replace purple gradient with domain-calibrated OKLCH palette."
            })
        if sparkle_count > 1:
            anti_slop_distinctiveness -= 3
            defects_ranked.append({
                "severity": "low",
                "type": "ai_sparkle_infestation",
                "message": f"Excessive AI sparkle icons ({sparkle_count}) detected. Replace with domain-specific conceptual iconography.",
                "suggested_patch": "Use purposeful domain vector icons instead of repetitive sparkles."
            })
        if repeated_card_count >= 4:
            anti_slop_distinctiveness -= min(7, 2 + (repeated_card_count - 4))
        if duplicate_image_count:
            anti_slop_distinctiveness -= min(7, duplicate_image_count * 2)
        anti_slop_distinctiveness = max(0, anti_slop_distinctiveness)

        # Domain Fit: evidence — domain-specific semantic calibration and signature widget presence
        css_var_count = len(re.findall(r"var\(--", html_content))
        has_signature_widget = "signature-widget" in html_content or "data-widget" in html_content or "calculator" in html_content or "slider" in html_content or "STREAM STATE" in html_content or "وضعیت لحظه ای" in html_content
        domain_id = decision.get("genome", {}).get("domain") or decision.get("intent", {}).get("product_domain", "")
        html_domain_match = f'data-domain="{domain_id}"' in html_content if domain_id else False
        domain_term_matches = sum(1 for tok in domain_id.split("_") if len(tok) > 2 and tok.lower() in html_content.lower()) if domain_id else 0
        domain_fit = min(15, 6 + min(3, css_var_count // 3) + (2 if has_signature_widget else 0) + (2 if html_domain_match else 0) + min(2, domain_term_matches))

        # Usability: evidence — presence of interactive semantic elements and absence of div-onclick / broken anchors
        usability = 10
        if div_onclick:
            usability -= 4
        if broken_anchors:
            usability -= 4
        usability = max(0, usability)

        # Typography: evidence — character-rich font-family declarations beyond generic Inter
        has_font_family = bool(re.search(r"font-family\s*:", html_content) or "display-font" in html_content)
        is_only_inter = "family=Inter" in html_content and not any(f in html_content for f in ["Plus+Jakarta", "Playfair", "Space+Grotesk", "JetBrains", "Instrument", "Syne", "Fraunces", "Vazirmatn", "Shabnam"])
        
        typography = 5
        if has_font_family:
            typography += 3
        if not is_only_inter:
            typography += 2
        else:
            defects_ranked.append({
                "severity": "low",
                "type": "monotonous_typography",
                "message": "Generic Inter-only typography detected without distinct display character pairing.",
                "suggested_patch": "Pair body font with distinct display typography (e.g. Plus Jakarta Sans, Instrument Serif, Vazirmatn)."
            })
        typography = min(10, typography)

        # Responsive: evidence — mobile viewport meta tag presence
        responsive = 10 if 'name="viewport"' in html_content else 4

        # Brand Coherence: evidence — presence of CSS variable design tokens and OKLCH color space
        brand_token_signals = ["--vibe-primary", "--accent", "--surface", "--text-primary", "--border", "--canvas"]
        brand_matches = min(5, sum(1 for t in brand_token_signals if t in html_content))
        has_oklch = "oklch(" in html_content
        brand_coherence = min(10, round(brand_matches * 1.6) + (2 if has_oklch else 0))

        # Performance Budget: evidence — blur surface count measured above
        perf_budget = 5 if len(blur_matches) <= MAX_BLUR_SURFACES else 2

        scorecard = {
            "visual_hierarchy": visual_hierarchy,
            "anti_slop_distinctiveness": anti_slop_distinctiveness,
            "domain_fit": domain_fit,
            "usability": usability,
            "typography": typography,
            "responsive": responsive,
            "state_completeness": max(0, state_completeness_score),
            "brand_coherence": brand_coherence,
            "performance_budget": perf_budget
        }

        quality_score = round(float(sum(scorecard.values())), 1)
        hard_gates_pass = len(hard_gate_failures) == 0

        if hard_gates_pass and quality_score >= 85.0:
            acceptance_status = "ACCEPTED"
        elif not hard_gates_pass:
            acceptance_status = "REJECTED_CRITICAL"
        else:
            acceptance_status = "NEEDS_REFINEMENT"

        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "iteration": iteration,
            "evaluated_style": style_family,
            "hard_gates_pass": hard_gates_pass,
            "hard_gate_failures": hard_gate_failures,
            "quality_score": round(quality_score, 1),
            "score": round(quality_score, 1),
            "scorecard": scorecard,
            "defects_ranked": defects_ranked,
            "acceptance_status": acceptance_status
        }
