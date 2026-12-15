#!/usr/bin/env python3
"""Regression tests for media URL safety, provenance visibility, and domain-calibrated defaults."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from vibe_core.asset_director import AssetDirector
from vibe_core.generator import InterfaceGenerator


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    director = AssetDirector()

    # Data/telemetry dashboards must not inherit a decorative stock-photo hero.
    for domain in (
        "fintech_banking",
        "crypto_trading_web3",
        "devops_cloud_terminal",
        "saas_b2b_enterprise",
        "ai_developer_platform",
        "logistics_supply_chain",
        "cybersecurity_identity_auth",
    ):
        plan = director.build_media_plan(domain)
        check(plan["slots"]["hero"] is None, f"{domain} received an automatic stock-photo hero")
        check(plan["default_hero_policy"] == "disabled", f"{domain} did not declare its no-default-photo policy")

    # An explicit project asset remains usable even for a data-first domain.
    explicit = director.build_media_plan("fintech_banking", {
        "hero": {
            "asset_id": "product-screenshot-01",
            "url": "/assets/product-dashboard.webp",
            "alt": "Product dashboard",
            "source": "project_asset_library",
            "license": "project-owned",
        }
    })
    check(explicit["slots"]["hero"]["url"] == "/assets/product-dashboard.webp", "Explicit local asset was rejected")
    check(explicit["slots"]["hero"]["provenance_status"] == "declared", "Declared provenance was discarded")

    # Executable, insecure, protocol-relative, and traversal URLs must fail closed.
    unsafe_urls = (
        "javascript:alert(1)",
        "data:text/html,<script>alert(1)</script>",
        "http://untrusted.example/image.jpg",
        "//untrusted.example/image.jpg",
        "../../secrets/image.jpg",
    )
    for index, url in enumerate(unsafe_urls):
        result = director.build_media_plan("beauty_salon_studio", {
            "hero": {"asset_id": f"unsafe-{index}", "url": url, "alt": "Unsafe"}
        })
        check(result["slots"]["hero"] is None, f"Unsafe media URL was accepted: {url}")
        check(len(result["rejected_invalid_assets"]) == 1, f"No rejection reason recorded for: {url}")

    # HTML/JSX attributes are escaped independently from URL validation.
    hostile_alt = '" onerror="alert(1)'
    manifest = {
        "hero": {
            "asset_id": 'hero" onload="alert(1)',
            "url": "https://cdn.example.test/image.jpg?width=1200&fit=crop",
            "alt": hostile_alt,
            "source": "test-fixture",
        }
    }
    plan = director.build_media_plan("beauty_salon_studio", manifest)
    markup = director.generate_media_container_jsx("beauty_salon_studio", media_plan=plan)
    check("&amp;fit=crop" in markup, "URL query ampersands were not HTML escaped")
    check("&quot; onerror=&quot;alert(1)" in markup, "Alt attribute was not escaped")
    check('data-asset-id="hero&quot; onload=&quot;alert(1)"' in markup, "Asset ID attribute was not escaped")
    check(f'alt="{hostile_alt}"' not in markup, "Raw hostile alt attribute remains")

    # The full HTML generator must escape both image attributes and visible hero captions.
    html_output = InterfaceGenerator().generate_html({
        "genome": {"domain": "beauty_salon_studio", "style": "clean_stripe", "layout": {}},
        "intent": {
            "product_domain": "beauty_salon_studio",
            "language": "en",
            "blueprint": {"mock_data": {"en": {"headline": "Studio", "subheadline": "A considered studio."}}},
        },
        "media_manifest": {"hero": {
            "asset_id": "html-hero",
            "url": "https://cdn.example.test/hero.jpg",
            "alt": hostile_alt,
        }},
    })
    check(f'alt="{hostile_alt}"' not in html_output, "HTML generator emitted an unescaped image alt attribute")
    check(f'<bdi>{hostile_alt}</bdi>' not in html_output, "HTML generator emitted an unescaped hero caption")

    print("[PASS] Data-first domains do not receive default stock-photo heroes.")
    print("[PASS] Explicit project-owned assets retain provenance metadata.")
    print("[PASS] Unsafe URLs and path traversal fail closed with recorded reasons.")
    print("[PASS] URL, alt text, and asset identifiers are escaped in generated JSX.")
    print("[SUCCESS] Media asset safety tests passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
