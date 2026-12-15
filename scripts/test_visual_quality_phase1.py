#!/usr/bin/env python3
"""Focused regression coverage for visual-quality Phase 0 and Phase 1."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from vibe_core.asset_director import AssetDirector
from vibe_core.critic import DesignCritic, _count_duplicate_image_assets, _count_repetitive_card_groups
from vibe_core.domain_widgets import render_beauty_clinical_wellness, render_beauty_salon_studio
from vibe_core.healer import SelfHealingLoop
from vibe_core.sections_compiler import compile_domain_sections
from vibe_core.visual_critic import VisualCritic


def _check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    director = AssetDirector()

    # Card styling tokens alone must not increase hierarchy; homogeneous runs are penalized.
    common = """<!doctype html><html><head><meta name="viewport" content="width=device-width, initial-scale=1">
    <style>button:focus-visible { outline: 2px solid currentColor; }</style></head>
    <body><main><h1>Studio overview</h1><h2>Services</h2>{cards}</main></body></html>"""
    plain = common.replace("{cards}", "")
    three_cards = common.replace("{cards}", "".join(
        '<article class="p-6 rounded-xl bg-white shadow-sm"><span>Item</span></article>'
        for _ in range(3)
    ))
    four_cards = common.replace("{cards}", "".join(
        '<article class="p-6 rounded-xl bg-white shadow-sm"><span>Item</span></article>'
        for _ in range(4)
    ))

    critic = DesignCritic()
    plain_report = critic.critique(plain)
    three_report = critic.critique(three_cards)
    four_report = critic.critique(four_cards)
    _check(
        plain_report["scorecard"]["visual_hierarchy"] == three_report["scorecard"]["visual_hierarchy"],
        "Rounded/padding/surface card count must not reward visual hierarchy.",
    )
    _check(_count_repetitive_card_groups(four_cards) == 4, "Four identical sibling cards should be detected.")
    four_types = {item["type"] for item in four_report["defects_ranked"]}
    _check("homogeneous_card_fatigue" in four_types, "Configured homogeneous_card_fatigue rule did not run.")
    _check(
        four_report["scorecard"]["anti_slop_distinctiveness"]
        < three_report["scorecard"]["anti_slop_distinctiveness"],
        "Repeated card fatigue must lower distinctiveness.",
    )

    # Responsive CDN crops of one source image remain the same asset identity.
    duplicate_images = """
      <img src="https://cdn.example.test/photo-1?width=600" alt="One">
      <img src="https://cdn.example.test/photo-1?width=1200" alt="Same source">
    """
    _check(_count_duplicate_image_assets(duplicate_images) == 1, "Duplicate canonical image URL was not detected.")

    # clamp() is a valid display scale and must not trigger weak_hero_scale.
    visual = VisualCritic()
    _, clamp_defects, _ = visual._evaluate_hierarchy(
        '<h1 class="tracking-tight">A considered headline</h1>'
        '<style>h1 { font-size: clamp(2rem, 5vw, 4.5rem); }</style>'
    )
    _check(
        "weak_hero_scale" not in {item["type"] for item in clamp_defects},
        "CSS clamp() display typography was incorrectly penalized.",
    )

    # Asset plan allocates role-specific unique identities and requires real comparison media.
    manifest = {
        "slots": {
            "hero": {
                "asset_id": "hero-1",
                "url": "https://cdn.example.test/hero.jpg",
                "alt": "Hero image",
            },
            "services": [
                {"asset_id": "service-1", "url": "https://cdn.example.test/service.jpg", "alt": "Service"}
            ],
            "portfolio": [
                {"asset_id": "folio-1", "url": "https://cdn.example.test/portfolio.jpg", "alt": "Portfolio"},
                {"asset_id": "service-1", "url": "https://cdn.example.test/portfolio-duplicate.jpg", "alt": "Duplicate ID"}
            ],
            "before_after": {
                "before": {"asset_id": "case-before", "url": "https://cdn.example.test/before.jpg", "alt": "Before"},
                "after": {"asset_id": "case-after", "url": "https://cdn.example.test/after.jpg", "alt": "After"},
            },
        }
    }
    media_plan = director.build_media_plan("beauty_clinical_wellness", manifest)
    slots = media_plan["slots"]
    _check(slots["hero"]["asset_id"] == "hero-1", "Hero slot was not allocated.")
    _check(len(slots["services"]) == 1 and len(slots["portfolio"]) == 1, "Multi-slot assets were not allocated.")
    _check(slots["before"]["asset_id"] == "case-before", "Before image slot was not allocated.")
    _check(slots["after"]["asset_id"] == "case-after", "After image slot was not allocated.")
    _check(media_plan["unique_asset_count"] == 5, "Unique media count is inconsistent.")
    _check(
        len(media_plan["rejected_duplicates"]) == 1,
        "An asset ID reused in another media role must be rejected.",
    )
    _check(
        len(slots["portfolio"]) == 1,
        "Duplicate media identity should not occupy a second portfolio slot.",
    )

    hero_jsx = director.generate_media_container_jsx(
        "beauty_clinical_wellness",
        media_plan={"slots": {"hero": {"url": "https://cdn.example.test/hero.jpg", "alt": "Hero"}}},
    )
    _check('loading="eager"' in hero_jsx, "Hero image should load eagerly.")
    _check('fetchPriority="high"' in hero_jsx, "Hero image should receive high fetch priority.")
    _check('loading="lazy"' not in hero_jsx, "Hero media must not be lazy-loaded.")

    # Clinical Before/After is empty until two real sources exist; no decorative gradient stand-in.
    empty_clinical = render_beauty_clinical_wellness(False, {}, {})
    _check("from-stone-300" not in empty_clinical, "Synthetic gradient Before/After art remains.")
    _check("<img" not in empty_clinical, "Clinical comparison fabricated media without source assets.")
    real_clinical = render_beauty_clinical_wellness(False, {}, {"_media_plan": media_plan})
    _check("before.jpg" in real_clinical and "after.jpg" in real_clinical, "Verified comparison media was not rendered.")

    # Salon/studio has its own unboxed renderer and does not inherit the healthcare compiler.
    salon_blueprint = {
        "services": [{"title": "Brow design", "description": "Consultation and shaping"}],
        "_media_plan": media_plan,
    }
    salon_widget = render_beauty_salon_studio(False, {}, salon_blueprint)
    _check("Brow design" in salon_widget, "Salon services were not rendered.")
    _check("portfolio.jpg" in salon_widget, "Salon portfolio media slot was not rendered.")
    salon_sections = compile_domain_sections(
        "beauty_salon_studio", salon_blueprint, {}, "", "", False
    )
    clinical_sections = compile_domain_sections(
        "beauty_clinical_wellness", {}, {}, "", "", False
    )
    _check('data-domain-section="beauty-salon"' in salon_sections, "Salon compiler did not select its dedicated path.")
    _check("Clinical Treatments" not in salon_sections, "Salon content leaked into the healthcare compiler.")
    _check("Clinical Treatments" in clinical_sections, "Existing clinical compiler was not preserved.")

    # The three composition primitives work across unrelated domains.
    for domain_id in ("fintech_banking", "food_restaurant_cafe", "healthcare_hospital_medical"):
        for archetype in ("editorial-index-list", "full-bleed", "asymmetric-split"):
            output = compile_domain_sections(
                domain_id,
                {"mock_data": {"en": {"headline": "A useful headline", "subheadline": "Details"}}},
                {}, "", "", False,
                composition_archetype=archetype,
                media_plan=media_plan,
            )
            _check(
                f'data-composition="{archetype}"' in output,
                f"{archetype} did not override the legacy compiler for {domain_id}.",
            )

    # A decision-selected macro archetype must override the domain's legacy default.
    editorial_override = compile_domain_sections(
        "fintech_banking",
        {"mock_data": {"en": {"headline": "Financial services", "subheadline": "A clear explanation"}}},
        {}, "", "", False,
        composition_archetype="editorial_asymmetric_spread",
    )
    _check('id="curated"' in editorial_override, "Selected editorial macro was replaced by the FinTech default.")
    _check("Haute Couture" not in editorial_override, "Editorial macro leaked unrelated luxury-fashion copy.")

    # The healer keeps hygiene patches surgical and sends structural defects down a separate path.
    prompt = SelfHealingLoop().build_correction_prompt(
        {
            "acceptance_status": "NEEDS_REFINEMENT",
            "quality_score": 60,
            "defects_ranked": [
                {
                    "severity": "high",
                    "type": "homogeneous_card_fatigue",
                    "message": "Four identical sibling cards.",
                    "suggested_patch": "Recompose as an unboxed Editorial Index List.",
                },
                {
                    "severity": "low",
                    "type": "raw_emoji_detected",
                    "message": "Replace the decorative emoji.",
                    "suggested_patch": "Use a semantic SVG icon.",
                },
            ],
        }
    )
    _check("STRUCTURAL DESIGN REPAIRS" in prompt, "Structural defects were not isolated in the healer prompt.")
    _check("HYGIENE / ACCESSIBILITY REPAIRS" in prompt, "Hygiene defects were not isolated in the healer prompt.")
    _check("Never flatten asymmetrical" in prompt, "The healer does not protect bold compositions.")

    print("[PASS] Visual hierarchy no longer rewards card-count tokens.")
    print("[PASS] Card fatigue, duplicate media, clamp typography, and anti-pattern rules are active.")
    print("[PASS] Multi-slot uniqueness, eager hero priority, and evidence-backed Before/After are enforced.")
    print("[PASS] Salon/studio is isolated from Healthcare and all three unboxed primitives compile across domains.")
    print("[PASS] Healer separates structural work from hygiene while preserving art direction.")
    print("[SUCCESS] Visual-quality Phase 0/1 regression tests passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
