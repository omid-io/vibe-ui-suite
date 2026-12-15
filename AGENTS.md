# 🎨 Vibe UI Suite — Workspace Directives & Architecture

> **Single Source of Truth for Frontend, UI/UX, and Web Design across the ecosystem.**

---

## 1. Core Architecture: Sovereign Foreman & Dual-Mode Swarm
All UI design in this repository executes via `vibe-ui-agent` (Sovereign Swarm Foreman):
- **Single Point of Contact & Fail-Closed Anti-Laziness:** The host agent dispatches `vibe-ui-agent` via `invoke_subagent`. On Turn 1, `vibe-ui-agent` verifies required tools (`invoke_subagent`, `run_command`, `read_file`/`view_file`) and aborts with `BLOCKED: Missing runtime tools (...)` if missing—never falling back to single-turn inline HTML.
- **Default Mode (Custom Apps, Dashboards, Redesigns, API-Backed UIs):** Orchestrates a real LLM subagent swarm via `invoke_subagent`:
  1. **Phase 1 (Parallel Discovery & Visual Research):** `vibe-concept-architect` (inspects target backend/API/routes, builds Macro Concept Manifest + signature delights) + `vibe-trend-hunter` (visual trend hunting via `search_web` + real reference PNGs in `<target_dir>/.vibe/references/` + `python vibe_cli.py inspire`).
  2. **Phase 2 (Art Direction):** `vibe-art-director` (8 Unified Visual Chemistries, 5-Pillar "WOW!" Craft, Light-First Canonical Standard, Anti-Suffocating Rule, expressive `oklch(...)` palette freedom, `:focus-visible`, `@media (prefers-reduced-motion: reduce)`).
  3. **Phase 3 (Master Engineering Build):** `vibe-master-builder` (writes custom API-wired code directly to target file with depth/lighting/choreographed motion/editorial drama, zero raw Unicode emojis).
  4. **Phase 4 (Closed-Loop Gate, max 3 heal iterations):** `vibe-tech-auditor` (`python vibe_cli.py inspect <target> --json` 0 FAILs, `python vibe_cli.py critique <target>` not `REJECTED_CRITICAL`, syntax checks `node -c` / `tsc --noEmit`) + `vibe-visual-auditor` (real rendered screenshots at `390x844`, `768x1024`, `1440x900` via browser tools exposed by the active AI harness—or explicitly `NOT_EVALUATED` if no browser tool is exposed—never touching the user's personal Chrome, comparative visual PNG inspection against `.vibe/references/*.png`, semantic image & "WOW!" craft gate, 0px overflow, 0 console errors, `<target_dir>/.vibe/browser-evidence.json` validated via `python vibe_cli.py browser-evidence validate`).
- **Quick Prototype Mode (`vibe_cli.py swarm`):** `python vibe_cli.py swarm "<prompt>" --json` is explicitly scoped ONLY to quick static marketing prototypes and CI smoke tests.
- **Consolidated Delivery & Persistent Audit Report:** `vibe-ui-agent` writes `<target_dir>/.vibe/VIBE_UI_REPORT.md` logging every phase's subagent IDs, search URLs, `inspire` matches, internal assets/skills used, `inspect`/syntax outputs, and honest visual critique, then delivers a consolidated summary with a verifiable Proof Receipt.

---

## 2. Spatial & Aesthetic Standards
- **Peak Creativity & Maximum Innovation Mandate:** All agents across the swarm (`vibe-concept-architect`, `vibe-trend-hunter`, `vibe-art-director`, `vibe-master-builder`, `vibe-visual-auditor`, `vibe-tech-auditor`) MUST ALWAYS operate with the highest level of creativity, boldness, and artistic depth. Generic, cookie-cutter, or repetitive boilerplate solutions are strictly forbidden. Every interface, spatial composition, visual rhythm, micro-interaction, and layout archetype must reflect tailored domain-specific elegance, bold aesthetic innovation, and elite craftsmanship.
- **Anti-Cosmetic-Patch Invariant:** Shallow skin patches (tweaking colors or emojis while leaving dead layouts untouched) are strictly forbidden. UI work mandates structural spatial overhaul, dual-theme support, and harness-native browser evidence verification.
- **Anti-Bento-Dogma Invariant:** Never dogmatically default to repetitive "Bento Grid" card boxes. Form follows function: employ asymmetric flows, single hero focal points, continuous timelines, or high-density operational tables.
- **Creative Synthesis Standard:** Never clone benchmark templates (Mobbin, Dribbble, Awwwards) verbatim. Synthesize core mechanics into bespoke interfaces authentic to the specific project domain.
- **Mandatory Light-First Canonical Standard:** The LIGHT THEME is ALWAYS the primary, default, and canonical design. All layouts, typography, shadows, micro-interactions, and contrast ratios MUST be designed, rendered, and visually audited in LIGHT THEME first. Palette: Pure crisp surfaces (`#ffffff`, `#f8fafc`), subtle slate borders (`#e2e8f0`), deep graphite typography (`#0f172a` / `#334155`), and vibrant, high-clarity brand accents.
- **Anti-Suffocating Rule (Absolute Prohibition of Flat Muddy Dark Themes):** NEVER generate flat, pitch-black (`#000000`, `#0a0a0a`) or muddy grey voids with dull low-contrast text. Dark theme is strictly a SECONDARY layer. When implemented, it must feel like a premium OLED cockpit:
  - Deep midnight blue/slate foundations (`#0b0f19`, `#0f172a`), NOT dirty charcoal.
  - Specular glass highlights (`box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08)`), luminous neon badges, and crisp AA/AAA contrast ratios.
- **On-Demand RTL Protocol:** Native Persian-only apps use `<html lang="fa" dir="rtl">` + `<bdi dir="ltr">` for `@handles`/URLs/numbers/code (`direction: ltr !important`); bilingual/LTR-first apps keep `<html dir="ltr">` + scoped `dir="rtl"` + `<bdi dir="ltr">` with non-mirrored coordinates and Vazirmatn fallback per `RTL.md`.
---

## 3. Mandatory Multi-Registry Release Law ("Publish")
Whenever publishing or releasing this suite:
1. **Version Bump & Skill Sync:** Synchronize canonical semantic version across all manifests (`version.manifest.json`, `package.json` in root, packages, starter) and sync all skills from `skills/` to `.agents/skills/` and `packages/vibe-ui-suite/skills/`.
2. **Changelog & Readme Update:** Record changes in root `CHANGELOG.md` and `packages/vibe-ui-vscode/CHANGELOG.md`. Update `README.md` if features, tokens, or options changed.
3. **Mandatory Pre-Release Inspector Agent Audit (Regression & Compatibility Gate):** Before proceeding to deployment, always dispatch an independent Inspector/Auditor Agent (or run adversarial multi-file diff inspection) to audit all code changes. The inspector must verify that newly added features or modifications do not introduce regressions, break backwards compatibility, or create conflicts/inconsistencies with existing components, templates, CLI commands, tokens, or prior architectural standards.
4. **Build & Automated Quality Gates:** Run `python scripts/validate_versions.py`, `python evals/run_evals.py --json`, and Gitleaks scan (`E:\programming\Tools\gitleaks\gitleaks.exe`).
5. **NPM & Open-VSX Publishing:** Build `packages/vibe-ui-suite` and package `vibe-ui-vscode-*.vsix`. Commit, tag (`vX.Y.Z`), and push to GitHub to trigger automated publishing to **NPM** and **Open-VSX** via `.github/workflows/publish.yml`.
6. **Microsoft Visual Studio Marketplace Upload:** Upload the generated VSIX through the publisher dashboard at `https://marketplace.visualstudio.com/manage/publishers/omid-io` using browser capabilities already exposed by the active harness, then verify marketplace status.

---

## 4. Mandatory Pre-Publish Compatibility & Regression Inspector Gate
- **Zero-Conflict & Zero-Regression Law:** Under no circumstances may any release, package bump, or git tag be pushed without prior adversarial review by a dedicated Inspector Agent.
- **Inspector Mandate:**
  1. Inspect the full `git diff` against the previous stable state.
  2. Verify that newly introduced capabilities, agents, or CLI arguments do not break legacy workflows, component contracts, or starter examples (`examples/nextjs-starter`).
  3. Ensure token names, schema versions, and manifest exports maintain seamless consistency and backwards compatibility across the monorepo.
  4. If any conflict, regression, or inconsistency is detected, deployment is strictly blocked until the defect is resolved.

---

## 5. Zero-Unsolicited-Version Invariant (No Version Spam)
- Agents and swarm orchestrators must **NEVER mention, quote, or announce version numbers** in greetings, chat introductions, status banners, or conversational responses unless the user explicitly asks for the version.
- Version numbers belong exclusively in canonical machine manifests (`version.manifest.json`, `package.json`), CLI `--version` output, and release changelogs.
- Agent specification files, frontmatter descriptions, prompt headers, and README documentation must never hardcode version numbers (`README.md`, `README.fa.md`, and package READMEs remain strictly evergreen).

---

## 6. Continuous GitHub Sync Mandate (Push Without Unrequested Release)
- Within the `vibe-ui-suite` repository, always commit and push verified code/documentation changes to `origin main` at the conclusion of every task so GitHub stays up to date (for external client projects, ask before pushing).
- Do **NOT** bump versions, create release tags, or trigger multi-registry publishing (NPM / Open-VSX / Visual Studio Marketplace) unless the user explicitly asks to publish/release.
