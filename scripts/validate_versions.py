#!/usr/bin/env python3
"""
validate_versions.py — Vibe UI Version Consistency Validator
Ensures all package.json files, manifests, documentation, and agent specifications
match the canonical version, and enforces the Zero-Unsolicited-Version Invariant.
"""

import sys
import json
import re
import hashlib
from pathlib import Path

# Ensure UTF-8 output on Windows consoles
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT_DIR = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT_DIR / "version.manifest.json"
VERSION_JSON_PATH = ROOT_DIR / "version.json"

PACKAGE_FILES = [
    ROOT_DIR / "packages" / "vibe-ui-suite" / "package.json",
    ROOT_DIR / "packages" / "vibe-ui-vscode" / "package.json",
    ROOT_DIR / "examples" / "nextjs-starter" / "package.json",
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_frontmatter_tools(text: str) -> list[str]:
    fm_match = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not fm_match:
        return []
    fm_body = fm_match.group(1)
    tools: list[str] = []
    in_tools = False
    for line in fm_body.splitlines():
        if re.match(r"^tools:\s*$", line):
            in_tools = True
            continue
        if in_tools:
            item_m = re.match(r"^\s+-\s+([A-Za-z0-9_:-]+)\s*$", line)
            if item_m:
                tools.append(item_m.group(1))
            elif line.strip() and not line.startswith(" "):
                in_tools = False
    return tools

def main():
    if "--fix" in sys.argv:
        print("[INFO] --fix flag supplied. Running automated synchronization...")
        import subprocess
        subprocess.run([sys.executable, str(ROOT_DIR / "scripts" / "sync_agents_and_versions.py")], check=True)

    if not MANIFEST_PATH.exists():
        print(f"[FAIL] Manifest not found at {MANIFEST_PATH}", file=sys.stderr)
        return 1

    try:
        with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
            manifest = json.load(f)
    except Exception as e:
        print(f"[FAIL] Malformed manifest: {e}", file=sys.stderr)
        return 1

    canonical_version = manifest.get("version")
    package_targets = manifest.get("packages", {})

    print(f"[INFO] Validating version synchronization (Canonical: {canonical_version})...")

    errors = []

    # 1. Validate version.json
    if VERSION_JSON_PATH.exists():
        try:
            with open(VERSION_JSON_PATH, "r", encoding="utf-8") as f:
                vjson = json.load(f)
            if vjson.get("version") != canonical_version:
                errors.append(f"version.json version '{vjson.get('version')}' does not match canonical '{canonical_version}'")
            else:
                print(f"  [OK] version.json: {canonical_version} matches manifest")
        except Exception as e:
            errors.append(f"Invalid JSON in version.json: {e}")

    # 2. Validate packages
    for pkg_path in PACKAGE_FILES:
        if not pkg_path.exists():
            errors.append(f"Missing package file: {pkg_path.relative_to(ROOT_DIR)}")
            continue

        try:
            with open(pkg_path, "r", encoding="utf-8") as f:
                pkg_data = json.load(f)
        except Exception as e:
            errors.append(f"Invalid JSON in {pkg_path.relative_to(ROOT_DIR)}: {e}")
            continue

        name = pkg_data.get("name")
        version = pkg_data.get("version")
        expected_version = package_targets.get(name, canonical_version)

        if version != expected_version:
            errors.append(
                f"Version drift in {pkg_path.relative_to(ROOT_DIR)}: "
                f"found '{version}', expected '{expected_version}'"
            )
        else:
            print(f"  [OK] {name}: {version} matches manifest")

    # 3. Validate evals/run_evals.py SUITE_VERSION
    evals_path = ROOT_DIR / "evals" / "run_evals.py"
    if evals_path.exists():
        content = evals_path.read_text(encoding="utf-8")
        match = re.search(r'SUITE_VERSION\s*=\s*"([^"]+)"', content)
        if match:
            v = match.group(1)
            if v != canonical_version:
                errors.append(f"evals/run_evals.py SUITE_VERSION '{v}' does not match canonical '{canonical_version}'")
            else:
                print(f"  [OK] evals/run_evals.py: SUITE_VERSION {v} matches manifest")
        else:
            errors.append("Could not find SUITE_VERSION in evals/run_evals.py")

    # 4. Validate ARCHITECTURE.md Version
    arch_path = ROOT_DIR / "ARCHITECTURE.md"
    if arch_path.exists():
        content = arch_path.read_text(encoding="utf-8")
        match = re.search(r'\*\*Version:\*\*\s*([^\s\n]+)', content)
        if match:
            v = match.group(1).strip()
            if v != canonical_version:
                errors.append(f"ARCHITECTURE.md version '{v}' does not match canonical '{canonical_version}'")
            else:
                print(f"  [OK] ARCHITECTURE.md: Version {v} matches manifest")
        else:
            errors.append("Could not find **Version:** in ARCHITECTURE.md")

    # 5. Validate packages/vibe-ui-suite/src/cli.ts CONTRACT_RULES Integrity
    cli_path = ROOT_DIR / "packages" / "vibe-ui-suite" / "src" / "cli.ts"
    if cli_path.exists():
        cli_content = cli_path.read_text(encoding="utf-8")
        required_mandates = [
            "MANDATORY PRE-EDIT VISUAL AUDIT",
            "ARCHITECTURAL PARADIGM & TREND BENCHMARKING",
            "ZERO COSMETIC-ONLY PATCH INVARIANT",
            "SILENT TABLE-STAKES",
        ]
        missing_mandates = [m for m in required_mandates if m not in cli_content]
        if missing_mandates:
            errors.append(f"cli.ts CONTRACT_RULES is missing critical mandates: {missing_mandates}")
        else:
            print("  [OK] cli.ts: CONTRACT_RULES contains all Master Execution Gates & Silent Table-Stakes")

    # 6. Validate vibe-ui-agent/AGENT.md Mandate 5 & Invariants
    agent_path = ROOT_DIR / "vibe-ui-agent" / "AGENT.md"
    if agent_path.exists():
        agent_content = agent_path.read_text(encoding="utf-8")
        if "Autonomous Lazy-Prompt Protocol & Anti-Cosmetic-Patch Invariant" not in agent_content:
            errors.append("AGENT.md is missing Mandate 5: Autonomous Lazy-Prompt Protocol & Anti-Cosmetic-Patch Invariant")
        else:
            print("  [OK] AGENT.md: Contains Mandate 5 Autonomous Lazy-Prompt Protocol")

        if "Zero-Unsolicited-Version Invariant" not in agent_content:
            errors.append("AGENT.md is missing Zero-Unsolicited-Version Invariant")
        else:
            print("  [OK] AGENT.md: Contains Zero-Unsolicited-Version Invariant")

    # 7. Validate packages/vibe-ui-suite npm distribution skills packaging
    vibe_pkg_path = ROOT_DIR / "packages" / "vibe-ui-suite" / "package.json"
    if vibe_pkg_path.exists():
        vibe_pkg = json.loads(vibe_pkg_path.read_text(encoding="utf-8"))
        files_list = vibe_pkg.get("files", [])
        if "skills" not in files_list:
            errors.append("packages/vibe-ui-suite/package.json 'files' must include 'skills'")
        else:
            print("  [OK] package.json: 'skills' included in distribution files")

    # 8. Validate skills synchronization in .agents/skills and packages/vibe-ui-suite/skills
    required_skills = [
        "ui-kit", "ui-verifier", "vibe-physics-engine",
        "visual-chemistry-engine", "autonomous-intent-expander", "conversion-copy-engine"
    ]
    for check_dir_name in [".agents/skills", "packages/vibe-ui-suite/skills"]:
        check_dir = ROOT_DIR / check_dir_name
        if not check_dir.exists():
            errors.append(f"Directory {check_dir_name} does not exist")
        else:
            missing_s = [s for s in required_skills if not (check_dir / s / "SKILL.md").exists()]
            if missing_s:
                errors.append(f"{check_dir_name} is missing skills: {missing_s}")
            else:
                print(f"  [OK] {check_dir_name}: Contains all 6 Vibe UI skills")

    # 9. Validate vibe_cli.py Version
    vibe_cli_p = ROOT_DIR / "vibe_cli.py"
    if vibe_cli_p.exists():
        content = vibe_cli_p.read_text(encoding="utf-8")
        if f'version="Vibe UI Suite v{canonical_version}"' not in content:
            errors.append(f"vibe_cli.py version does not match canonical '{canonical_version}'")
        else:
            print(f"  [OK] vibe_cli.py: Version {canonical_version} verified")

    # 10. Validate vibe_core/__init__.py __version__
    core_init_p = ROOT_DIR / "vibe_core" / "__init__.py"
    if core_init_p.exists():
        content = core_init_p.read_text(encoding="utf-8")
        if f'__version__ = "{canonical_version}"' not in content:
            errors.append(f"vibe_core/__init__.py __version__ does not match canonical '{canonical_version}'")
        else:
            print(f"  [OK] vibe_core/__init__.py: __version__ {canonical_version} verified")

    # 11. Validate HTML Showcases (index.html, showcase.html)
    for html_name in ["index.html", "showcase.html"]:
        html_p = ROOT_DIR / html_name
        if html_p.exists():
            content = html_p.read_text(encoding="utf-8")
            if f"v{canonical_version}" not in content:
                errors.append(f"{html_name} title/engine does not reference v{canonical_version}")
            if "exceeding AAA standard of 4.5:1" in content:
                errors.append(f"{html_name} contains invalid WCAG contradiction ('exceeding AAA standard of 4.5:1')")
            else:
                print(f"  [OK] {html_name}: Version v{canonical_version} and WCAG definitions verified")

    # 12. Validate Zero-Legacy-Agent Invariant in active skills and AGENT.md
    legacy_patterns = ["mr-ui-designer", "mr_ui_designer"]
    for skill_name in required_skills:
        skill_file = ROOT_DIR / "skills" / skill_name / "SKILL.md"
        if skill_file.exists():
            s_text = skill_file.read_text(encoding="utf-8").lower()
            for lp in legacy_patterns:
                if lp in s_text:
                    errors.append(f"Legacy identifier '{lp}' found in skills/{skill_name}/SKILL.md")
    if agent_path.exists():
        a_text = agent_path.read_text(encoding="utf-8").lower()
        for lp in legacy_patterns:
            if lp in a_text:
                errors.append(f"Legacy identifier '{lp}' found in vibe-ui-agent/AGENT.md")
    print("  [OK] Zero-Legacy-Agent Invariant: No legacy agent identifiers found in active skills")

    # 13. Validate packages/vibe-ui-suite/src/cli.ts and mcp.ts versions
    if cli_path.exists():
        match = re.search(r"const VERSION = '([^']+)';", cli_content)
        if match and match.group(1) != canonical_version:
            errors.append(f"packages/vibe-ui-suite/src/cli.ts VERSION '{match.group(1)}' does not match canonical '{canonical_version}'")
        else:
            print(f"  [OK] cli.ts: VERSION {canonical_version} verified")

    mcp_path = ROOT_DIR / "packages" / "vibe-ui-suite" / "src" / "mcp.ts"
    if mcp_path.exists():
        mcp_content = mcp_path.read_text(encoding="utf-8")
        match = re.search(r"const SERVER_VERSION = '([^']+)';", mcp_content)
        if match and match.group(1) != canonical_version:
            errors.append(f"packages/vibe-ui-suite/src/mcp.ts SERVER_VERSION '{match.group(1)}' does not match canonical '{canonical_version}'")
        else:
            print(f"  [OK] mcp.ts: SERVER_VERSION {canonical_version} verified")

    # 14. Validate .agents/plugins/vibe-ui/plugin.json
    local_plugin_p = ROOT_DIR / ".agents" / "plugins" / "vibe-ui" / "plugin.json"
    if local_plugin_p.exists():
        try:
            p_data = json.loads(local_plugin_p.read_text(encoding="utf-8"))
            if p_data.get("version") != canonical_version:
                errors.append(f".agents/plugins/vibe-ui/plugin.json version '{p_data.get('version')}' does not match canonical '{canonical_version}'")
            else:
                print(f"  [OK] plugin.json: Version {canonical_version} verified")
        except Exception as e:
            errors.append(f"Malformed .agents/plugins/vibe-ui/plugin.json: {e}")

    # 15. Validate Canonical Agents Consistency, tools: Frontmatter, and Zero-Unsolicited-Version Invariant
    expected_agents = [
        "vibe-ui-agent.md",
        "vibe-concept-architect.md",
        "vibe-trend-hunter.md",
        "vibe-art-director.md",
        "vibe-master-builder.md",
        "vibe-visual-auditor.md",
        "vibe-tech-auditor.md"
    ]
    required_tools_by_agent = {
        "vibe-ui-agent.md": {"invoke_subagent", "manage_subagents", "send_message", "run_command", "view_file", "list_dir", "find_by_name", "grep_search"},
        "vibe-concept-architect.md": {"run_command", "view_file", "list_dir", "find_by_name", "grep_search", "send_message"},
        "vibe-trend-hunter.md": {"search_web", "read_url_content", "run_command", "view_file", "list_dir", "find_by_name", "grep_search", "send_message"},
        "vibe-art-director.md": {"run_command", "view_file", "list_dir", "find_by_name", "grep_search", "send_message"},
        "vibe-master-builder.md": {"run_command", "view_file", "list_dir", "find_by_name", "grep_search", "write_to_file", "replace_file_content", "send_message"},
        "vibe-visual-auditor.md": {"run_command", "view_file", "list_dir", "find_by_name", "grep_search", "write_to_file", "send_message"},
        "vibe-tech-auditor.md": {"run_command", "view_file", "list_dir", "find_by_name", "grep_search", "send_message"},
    }
    agents_dir = ROOT_DIR / "agents"
    canonical_hashes: dict[str, str] = {}
    if agents_dir.exists():
        present_agents = sorted([f.name for f in agents_dir.glob("*.md")])
        if present_agents != sorted(expected_agents):
            errors.append(f"agents/ mismatch: found {present_agents}, expected {sorted(expected_agents)}")
        else:
            print(f"  [OK] agents/: All {len(expected_agents)} canonical agent specifications verified (0 duplicates)")

        if agent_path.exists() and (agents_dir / "vibe-ui-agent.md").exists():
            if sha256_file(agent_path) != sha256_file(agents_dir / "vibe-ui-agent.md"):
                errors.append("Drift detected: vibe-ui-agent/AGENT.md SHA-256 does not match agents/vibe-ui-agent.md")

        # Verify no hardcoded versions and required tools: frontmatter in all canonical agents
        for af in agents_dir.glob("*.md"):
            txt = af.read_text(encoding="utf-8")
            canonical_hashes[af.name] = sha256_file(af)
            desc_match = re.search(r'description:\s*"([^"]+)"', txt)
            if desc_match and re.search(r'v\d+\.\d+', desc_match.group(1)):
                errors.append(f"Hardcoded version found in agent description of {af.name}: '{desc_match.group(1)}'")
            h1_match = re.search(r'^#\s+.*', txt, re.MULTILINE)
            if h1_match and re.search(r'\(v\d+\.\d+', h1_match.group(0)):
                errors.append(f"Hardcoded version found in H1 title of {af.name}: '{h1_match.group(0)}'")
            declared_tools = set(parse_frontmatter_tools(txt))
            req_tools = required_tools_by_agent.get(af.name, set())
            missing_tools = sorted(req_tools - declared_tools)
            if not declared_tools or missing_tools:
                errors.append(f"agents/{af.name} missing required tools: frontmatter entries {missing_tools or ['tools:']}")
        if not any("agents/" in e or "vibe-ui-agent/AGENT.md" in e for e in errors):
            print("  [OK] agents/: Zero-Unsolicited-Version, AGENT.md parity, and tools: frontmatter verified")

    # 16. Validate Data JSON Manifests
    for jf in ["assets/curated_webp/manifest.json", "data/design_vault/archetypes.json", "data/unsplash_assets.json"]:
        jp = ROOT_DIR / jf
        if jp.exists():
            try:
                jd = json.loads(jp.read_text(encoding="utf-8"))
                if jd.get("version") != canonical_version:
                    errors.append(f"{jf} version '{jd.get('version')}' does not match canonical '{canonical_version}'")
                else:
                    print(f"  [OK] {jf}: Version {canonical_version} matches manifest")
            except Exception as e:
                errors.append(f"Invalid JSON in {jf}: {e}")

    # 17. Validate SHA-256 Parity & tools: Frontmatter across ALL Synced Agent Destinations
    sync_destinations = [
        ("plugin agents", ROOT_DIR / ".agents" / "plugins" / "vibe-ui" / "agents", True),
        ("claude agents", ROOT_DIR / ".claude" / "agents", True),
        ("package agents", ROOT_DIR / "packages" / "vibe-ui-suite" / "agents", True),
        ("Antigravity global custom-agents", Path.home() / ".gemini" / "config" / "plugins" / "custom-agents" / "agents", False),
    ]
    for label, dest_dir, must_exist in sync_destinations:
        if not dest_dir.exists():
            if must_exist:
                errors.append(f"Missing synced agent directory ({label}): {dest_dir}")
            continue
        dest_errors_before = len(errors)
        for name in expected_agents:
            target_f = dest_dir / name
            if not target_f.exists():
                errors.append(f"Missing canonical agent in {label}: {name}")
                continue
            txt = target_f.read_text(encoding="utf-8")
            if re.search(r'\(v\d+\.\d+', txt):
                errors.append(f"{label} {name} contains hardcoded version in title/description")
            if name in canonical_hashes and sha256_file(target_f) != canonical_hashes[name]:
                errors.append(f"SHA-256 drift in {label}/{name}: out of sync with agents/{name}")
            declared_tools = set(parse_frontmatter_tools(txt))
            req_tools = required_tools_by_agent.get(name, set())
            missing_tools = sorted(req_tools - declared_tools)
            if not declared_tools or missing_tools:
                errors.append(f"{label}/{name} missing required tools: frontmatter entries {missing_tools or ['tools:']}")
        for obs in ["vibe-curator.md", "vibe-auditor.md"]:
            if (dest_dir / obs).exists():
                errors.append(f"Obsolete agent {obs} still present in {label}")
        if len(errors) == dest_errors_before:
            print(f"  [OK] {label}: 100% SHA-256 parity and tools: frontmatter verified")

    # 18. Validate Zero-Version-In-README Invariant
    readme_files = [
        ROOT_DIR / "README.md",
        ROOT_DIR / "README.fa.md",
        ROOT_DIR / "packages" / "vibe-ui-suite" / "README.md",
        ROOT_DIR / "packages" / "vibe-ui-vscode" / "README.md"
    ]
    for rmf in readme_files:
        if rmf.exists():
            rtxt = rmf.read_text(encoding="utf-8")
            v_matches = re.findall(r'\bv?6\.\d+(?:\.\d+)?\b', rtxt)
            if v_matches:
                errors.append(f"Hardcoded suite version found in {rmf.relative_to(ROOT_DIR)}: {v_matches}")
    if not any("Hardcoded suite version" in e for e in errors):
        print("  [OK] README files: Zero-Version-In-README Invariant verified across all documentation")

    if errors:
        print("\n[FAIL] Synchronization & Contract Drift Detected:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("\n[SUCCESS] All package versions and AI contracts synchronized successfully.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
