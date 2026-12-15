#!/usr/bin/env python3
"""
scripts/sync_agents_and_versions.py
Synchronizes all canonical agent specifications from single sources of truth
(vibe-ui-agent/AGENT.md -> agents/vibe-ui-agent.md, and agents/vibe-*.md)
across all internal and global Antigravity destinations, synchronizes skills/,
validates required tools: frontmatter, strips unsolicited version numbers,
and cleans up obsolete agent files.
"""

import re
import shutil
import sys
from pathlib import Path

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT_DIR = Path(__file__).resolve().parent.parent
AGENTS_SRC = ROOT_DIR / "agents"
AGENT_MD = ROOT_DIR / "vibe-ui-agent" / "AGENT.md"

DEST_DIRS = [
    ROOT_DIR / ".agents" / "plugins" / "vibe-ui" / "agents",
    ROOT_DIR / ".claude" / "agents",
    ROOT_DIR / "packages" / "vibe-ui-suite" / "agents",
    Path.home() / ".gemini" / "config" / "plugins" / "custom-agents" / "agents",
]

CANONICAL_AGENTS = [
    "vibe-ui-agent.md",
    "vibe-concept-architect.md",
    "vibe-trend-hunter.md",
    "vibe-art-director.md",
    "vibe-master-builder.md",
    "vibe-visual-auditor.md",
    "vibe-tech-auditor.md",
]

OBSOLETE_VIBE_AGENTS = [
    "vibe-curator.md",
    "vibe-auditor.md",
]

SKILLS_SRC = ROOT_DIR / "skills"
SKILLS_DESTS = [
    ROOT_DIR / ".agents" / "skills",
    ROOT_DIR / "packages" / "vibe-ui-suite" / "skills",
]
CANONICAL_SKILLS = [
    "ui-kit",
    "ui-verifier",
    "vibe-physics-engine",
    "visual-chemistry-engine",
    "autonomous-intent-expander",
    "conversion-copy-engine",
]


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


def clean_agent_text(text: str) -> str:
    # Remove version annotations from descriptions/titles while keeping frontmatter intact
    text = re.sub(r'\(v\d+\.\d+(\.\d+)?\):\s*', '', text)
    text = re.sub(r'\(Vibe UI Suite v\d+\.\d+(\.\d+)?\):\s*', '', text)
    text = re.sub(r'\(v\d+\.\d+(\.\d+)?\)', '', text)
    text = re.sub(r'\(Vibe UI Suite v\d+\.\d+(\.\d+)?\)', '', text)
    text = re.sub(r'# 👑 vibe-ui-agent — Master UI/UX & Frontend Architect Agent(\s*\(v[^\)]+\))?', '# 👑 vibe-ui-agent — Master UI/UX & Frontend Architect Agent', text)
    return text


def sync_skills():
    if not SKILLS_SRC.exists():
        return
    for dest_root in SKILLS_DESTS:
        dest_root.mkdir(parents=True, exist_ok=True)
        for skill_name in CANONICAL_SKILLS:
            src_skill = SKILLS_SRC / skill_name
            if not src_skill.exists():
                continue
            dest_skill = dest_root / skill_name
            if dest_skill.exists():
                shutil.rmtree(dest_skill)
            shutil.copytree(src_skill, dest_skill)
        print(f"  [SYNC] Synchronized {len(CANONICAL_SKILLS)} canonical skills to {dest_root.relative_to(ROOT_DIR)}")


def main() -> int:
    print("[INFO] Cleaning and synchronizing Vibe UI agents and skills...")

    # 1. Canonical source: vibe-ui-agent/AGENT.md -> agents/vibe-ui-agent.md
    if not AGENT_MD.exists():
        print(f"[FAIL] Canonical orchestrator spec missing: {AGENT_MD}", file=sys.stderr)
        return 1

    raw = AGENT_MD.read_text(encoding="utf-8")
    cleaned = clean_agent_text(raw)
    if "Zero-Unsolicited-Version Invariant" not in cleaned:
        print("[FAIL] vibe-ui-agent/AGENT.md is missing Zero-Unsolicited-Version Invariant", file=sys.stderr)
        return 1
    if "Autonomous Lazy-Prompt Protocol & Anti-Cosmetic-Patch Invariant" not in cleaned:
        print("[FAIL] vibe-ui-agent/AGENT.md is missing Autonomous Lazy-Prompt Protocol", file=sys.stderr)
        return 1

    AGENT_MD.write_text(cleaned, encoding="utf-8")
    (AGENTS_SRC / "vibe-ui-agent.md").write_text(cleaned, encoding="utf-8")
    print("  [OK] Synchronized vibe-ui-agent/AGENT.md -> agents/vibe-ui-agent.md (single canonical source)")

    # 2. Clean and validate all canonical agents in agents/
    for agent_name in CANONICAL_AGENTS:
        agent_file = AGENTS_SRC / agent_name
        if not agent_file.exists():
            print(f"[FAIL] Missing canonical agent file: {agent_file}", file=sys.stderr)
            return 1
        txt = clean_agent_text(agent_file.read_text(encoding="utf-8"))
        tools = parse_frontmatter_tools(txt)
        if not tools:
            print(f"[FAIL] {agent_name} is missing required YAML frontmatter 'tools:' list", file=sys.stderr)
            return 1
        agent_file.write_text(txt, encoding="utf-8")
        print(f"  [OK] Verified {agent_name} ({len(tools)} tools declared)")

    # 3. Synchronize agents to all destinations
    for dest in DEST_DIRS:
        dest.mkdir(parents=True, exist_ok=True)
        print(f"  [SYNC] Synchronizing to {dest}...")

        for obs in OBSOLETE_VIBE_AGENTS:
            obs_path = dest / obs
            if obs_path.exists():
                obs_path.unlink()
                print(f"    - Removed obsolete {obs} from {dest.name}")

        for agent_name in CANONICAL_AGENTS:
            src = AGENTS_SRC / agent_name
            shutil.copy2(src, dest / agent_name)
            print(f"    + Synced {agent_name}")

    # 4. Synchronize skills/ -> .agents/skills/ and packages/vibe-ui-suite/skills/
    sync_skills()

    print("[SUCCESS] All agent definitions and skills sanitized and synchronized.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
