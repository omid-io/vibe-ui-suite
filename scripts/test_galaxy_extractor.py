#!/usr/bin/env python3
"""Regression tests for GalaxyEngine.get_component() and vibe_cli.py inspire --extract."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from vibe_core.galaxy_engine import GalaxyEngine


def _check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        galaxy_dir = Path(tmp)
        comp_dir = galaxy_dir / "Buttons"
        comp_dir.mkdir(parents=True)

        long_css = ".btn-second { " + ("box-shadow: 0 0 12px oklch(0.7 0.2 150); " * 25) + "}"
        sample_html = f"""<!-- From Uiverse.io by TestAuthor - Tags: luxury, button -->
<button class="btn-first">Reserve</button>
<style>
.btn-first {{ color: red; }}
</style>
<style>
{long_css}
</style>
<script type="module" src="https://cdn.example.com/motion.js"></script>
<script>console.log("init-1");</script>
<script>console.log("init-2");</script>
<script type="application/ld+json">{{"@context":"https://schema.org"}}</script>
"""
        (comp_dir / "test_luxury_btn.html").write_text(sample_html, encoding="utf-8")

        engine = GalaxyEngine(galaxy_dir=galaxy_dir, index_path=Path(tmp) / "galaxy_index.json")
        engine.build_index()
        comp = engine.get_component("Buttons/test_luxury_btn.html")
        _check(comp is not None, "Expected component to be extracted")
        _check(".btn-first" in comp["css"] and ".btn-second" in comp["css"], "Expected all <style> blocks to be extracted")
        _check(len(comp["css"]) > 500, "Expected full CSS > 500 chars without truncation")
        _check("init-1" in comp["js"] and "init-2" in comp["js"], "Expected all inline <script> blocks in js field")
        _check(
            len(comp["external_scripts"]) == 1 and comp["external_scripts"][0]["src"] == "https://cdn.example.com/motion.js",
            "Expected external <script src> to be preserved in external_scripts",
        )
        _check(
            'application/ld+json' in comp["html"],
            "Expected non-JS <script type='application/ld+json'> to be preserved in html",
        )

    # Verify real CLI inspire --extract on a live indexed component if galaxy_cache is present
    live_engine = GalaxyEngine()
    if live_engine.ensure_galaxy_dataset():
        matches = live_engine.search("button", limit=1)
        _check(bool(matches), "Expected at least one Galaxy match")
        rel = matches[0]["relative_path"]
        proc = subprocess.run(
            [sys.executable, str(ROOT_DIR / "vibe_cli.py"), "inspire", "--extract", rel, "--json"],
            capture_output=True,
            text=True,
            check=True,
        )
        parsed = json.loads(proc.stdout)
        _check("css" in parsed and "js" in parsed and "external_scripts" in parsed, "CLI JSON output missing extractor fields")

        proc_text = subprocess.run(
            [sys.executable, str(ROOT_DIR / "vibe_cli.py"), "inspire", "--extract", rel],
            capture_output=True,
            text=True,
            check=True,
        )
        _check("... [truncated]" not in proc_text.stdout, "CLI text output must not truncate CSS at 500 chars")

    print("[SUCCESS] Galaxy extractor regression tests passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
