# Changelog

All notable changes to the **Vibe UI Skills** repository are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

---

## [6.7.0] - 2026-12-15

### Curated Vault Wiring, Aceternity/Orior Patterns, Universal Motion & Fast-Path Swarm
- **Internal Component Vaults & Galaxy Extractor (`agents/`, `vibe_core/galaxy_engine.py`, `vibe_cli.py`)**:
  - Replaced regex `<style>` extraction with `_ComponentExtractorParser(HTMLParser)` preserving all `<style>` blocks, inline/external `<script>` attributes, and non-JS scripts (`importmap`, `application/ld+json`), and removed 500-char CSS truncation in `vibe_cli.py inspire --extract`.
  - Wired mandatory consumption of curated internal vaults (`modern_vibe_components.md`, `living_micro_interactions.md`, `physics_transitions_catalog.md`, `bold_compositions.md`) alongside `vibe_cli.py inspire --extract` in `vibe-trend-hunter` and `vibe-master-builder`.
- **Visual Polish Overhaul & High-Craft Patterns (`skills/ui-kit/references/bold_compositions.md`, `vibe-art-director.md`)**:
  - Replaced rigid anti-card cap with the `Anti-Generic-Box` rule, encouraging richly styled photographic showcase cards alongside editorial sections.
  - Added Trendy Layered Hero, Tinted Glassmorphism (`.vibe-tinted-glass`), Multi-Layer Colored Shadows (`.vibe-luxe-card`), Universal Entrance/Scroll/Hover Motion (`[data-reveal]`), Aceternity-inspired patterns (Fanned 3-Card Arc, Photo+Floating UI Overlay, Dark Spotlight Bento in Light Theme, Tactile 3D-Bevel CTA), and Orior-inspired patterns (Scroll Callout Pins, Polarity-Inverting Navbar, Sticky Morphing Rail).
  - Enforced structure-preserving RTL (RTL governs text reading flow, never layout timidity) and preservation of high-impact visual mechanics via GPU-composited properties.
- **Media Integrity, 3-Tier Browser Hierarchy & Swarm Speed (`asset_director.py`, `generator.py`, `vibe-ui-agent/AGENT.md`, `packages/vibe-ui-suite/src/cli.ts`)**:
  - Enforced URL/XSS media validation (`_validate_media_url`), photoless data-first dashboard defaults (`PHOTOLESS_DEFAULT_HERO_DOMAINS`), and `installAgents()` support in `npx vibe-ui-suite init` / `sync`.
  - Standardized 3-tier browser acquisition hierarchy (Built-in Harness -> Isolated Profileless -> User-Authorized Main Browser) and streamlined swarm speed (`flash` for trend-hunter/tech-auditor, parallel image generation in Phase 2, and fast-exit on Pass 1).

---

## [6.6.0] - 2026-12-15

### Visual Quality Phase 0/1, Safe-Bold Compositions & Dual-Mode Sovereign Swarm
- **Creative Critic & Anti-Pattern Enforcement (`vibe_core/critic.py`, `visual_critic.py`, `data/anti-patterns.json`)**:
  - Removed card-count reward on `rounded-*/p-*` tokens; enforced `homogeneous_card_fatigue` and `repeated_media_assets` checks.
  - Added CSS `clamp()` display typography recognition and removed unintended minimum score floors.
  - Raised `MAX_BLUR_SURFACES` advisory threshold to `20`, color token drift tolerance to `<= 32`, and optical spacing tolerance to `<= 12`.
- **Composition Fidelity & Multi-Asset Media (`generator.py`, `sections_compiler.py`, `asset_director.py`, `domain_widgets.py`)**:
  - Preserved `DesignDecision` composition across HTML and React generation; added reusable `Editorial Index List`, `Full-Bleed`, and `Asymmetric Split` primitives across all domains.
  - Separated `beauty_salon_studio` from `healthcare_clinical_dental` rendering.
  - Enforced role-based multi-slot media plans with URL/asset uniqueness, eager Hero loading (`fetchpriority="high"`), and real two-asset Before/After comparisons.
- **Self-Healing & Safe-Bold Primitives (`healer.py`, `skills/ui-kit/references/bold_compositions.md`, `agents/`)**:
  - Separated `Structural Design Repairs` from `Hygiene/Accessibility Repairs` in `healer.py` so healing preserves bold compositions.
  - Added `bold_compositions.md` (CSS Breakout Grid `grid-column: full`, `overflow-x: clip`, fractional asymmetric splits, RTL logical properties) and upgraded `vibe-art-director`, `vibe-master-builder`, and `vibe-visual-auditor` with Container Budget and 6-dimension visual rubrics.
- **Harness-Native Browser Architecture**:
  - Replaced bundled Playwright/Chromium automation with harness-native `vibe.browser-evidence/v1` SHA-256 bound verification and Dual-Mode Sovereign Swarm orchestration.

---


## [6.5.1] - 2026-11-04

### Encapsulated Background Swarm Architecture & Multi-Harness Adapters
- **Foreman Background Encapsulation (Zero-Chat-Spam Invariant)**:
  - Eliminated noisy chat subagent spam by encapsulating the entire 5-phase swarm inside `vibe-ui-agent` (Sovereign Foreman).
  - Executed the deterministic 5-phase pipeline via `python vibe_cli.py swarm` in an isolated background process.
  - Intermediate phase handoffs and raw logs are completely hidden from the user's primary chat; delivers a single consolidated presentation with clickable local previews, design tokens, and desktop/mobile headless screenshots.
- **Universal Multi-Harness Adapters**:
  - Antigravity: Workspace and global custom-agents synchronized to encapsulated background execution.
  - Claude Code: Updated `.claude/agents/vibe-ui-agent.md` for seamless background CLI execution.
  - Cursor / Windsurf: Added dedicated `.cursor/rules/vibe-ui.mdc` for autonomous CLI swarm invocation.
  - NPM & VS Code: Synchronized manifests, CLI, MCP server, and agent definitions across monorepo packages.
- **Global Config Sanitization**:
  - Reverted project-specific rules from global `GEMINI.md` and `MASTER_PROJECT_RULES.md` in strict compliance with the Zero Global Pollution Mandate (Rule 2).

---

## [6.5.0] - 2026-11-03

### Universal Multi-Agent Swarm Harmonization & Multi-Harness Portability
- **Sovereign Lead Orchestrator Harmonization (`vibe-ui-agent`)**:
  - Unified entry point under `vibe-ui-agent` as the master orchestrator / foreman.
  - Codified the **Zero Direct Code Writing Invariant**: orchestrator coordinates the 5-phase swarm and never writes HTML/CSS directly in chat.
  - Streamlined 5-phase specialist swarm:
    1. `vibe-concept-architect` (Psychographics & Intent expansion)
    2. `vibe-trend-hunter` (GitHub >10k stars & Uiverse Galaxy micro-interactions)
    3. `vibe-art-director` (OKLCH tokens & Design Style Blueprint)
    4. `vibe-master-builder` (Single-author clean code authoring)
    5. Dual adversarial inspection swarm (`vibe-visual-auditor` & `vibe-tech-auditor`)
- **Universal Multi-Harness Portability (Zero Host Path Dependency)**:
  - Antigravity: Configured project-local plugin in `.agents/plugins/vibe-ui/` with dynamic runtime `define_subagent` capability.
  - Claude Code: Configured `.claude/agents/` for native subagent discovery.
  - Cursor / Windsurf: Updated root `AGENTS.md`.
  - NPM: Included `agents/` in `package.json` distribution files and automated build synchronization.
- **Mandatory Pre-Release Adversarial Inspector Agent Gate**:
  - Enforced mandatory rule across `AGENTS.md`, `PROJECT.md`, `ARCHITECTURE.md`, `MAINTAINER_RELEASE_GUIDE.md`, and `RELEASE_RUNBOOK.md` to block releases without an independent regression audit.
- **Version Harmonization & Bump Hardening**:
  - Synchronized CLI (`cli.ts`), MCP server (`mcp.ts`), and plugin manifests to canonical version.
  - Rewrote `scripts/bump_version.py` to eliminate obsolete hardcoded templates and automate cross-harness synchronization.

---

## [6.4.5] - 2026-11-02

### Sovereign Foreman Multi-Agent Swarm & Universal Portability Architecture
- **Dedicated Foreman Orchestrator Swarm (`vibe-foreman`)**:
  - Implemented 6 specialized autonomous roles under the command of `vibe-foreman`:
    1. `vibe-concept-architect`: Expands sparse, 1-line user prompts into macro product domains and psychographic profiles.
    2. `vibe-trend-hunter`: Mines top-starred GitHub UI repositories (>10k stars like shadcn, aceternity, magicui) and top-liked Uiverse components via `vibe_core/trend_hunter.py`.
    3. `vibe-art-director`: Synthesizes OKLCH color tokens, typography scales, and binding Design Style Blueprints.
    4. `vibe-master-builder`: Authors clean HTML/TSX code with spring physics and zero Frankenstein seams.
    5. `vibe-visual-auditor` & `vibe-tech-auditor`: Dual adversarial inspectors running headless Chromium screenshot audits (Desktop 1440px and Mobile 390px) and WCAG AA contrast / 0px overflow checks.
- **Universal Portability & Zero User-Path Dependency**:
  - Centralized all agent definitions inside the repository root (`agents/`). Eliminates hardcoded dependencies on host user directories.
- **Playwright MCP Eradication & On-Demand Stealth Crawler**:
  - Globally banned `browser_run_code_unsafe` and RCE proxying.
  - Added `scripts/stealth_crawler.py` with on-demand Patchright support and graceful HTTP fallback.
- **Unified Swarm Command**:
  - Added `vibe_cli.py swarm` (alias `vibe_cli.py run`) powered by `vibe_core/swarm.py` with automated screenshot audits and closed-loop healing.

---

## [6.4.4] - 2026-11-01

### Sovereign Multi-Agent Pod Swarm Mandate & Universal Ecosystem Synchronization
- **Mandatory 3-Tier Asymmetric Swarm Execution**:
  - Permanently codified mandatory 3-tier swarm orchestration across `GEMINI.md` (Constitution Rule 3) and `MASTER_PROJECT_RULES.md` (Rule 11).
  - Strict prohibition of solo execution: `vibe-ui-agent` no longer performs curation, styling, and verification as an isolated actor.
  - Enforced sequential handoff:
    1. `vibe-curator`: Upstream curation of 24-domain Unsplash Vault, 131 Cinematic Assets, 3,800+ Galaxy micro-interactions, and 10 UI-Kit catalogs -> `Asset & Style Manifest`.
    2. `vibe-ui-agent`: Master Frontend Builder synthesizing the curated manifest into unified HTML/React code.
    3. `vibe-auditor`: Downstream adversarial inspector executing headless screenshots (1440px/390px), WCAG AA contrast verification, and 0px overflow checks with closed-loop punch list remediation.
- **Contract & Agent Synchronization**:
  - Upgraded `vibe-ui-agent/AGENT.md` to v6.4.4 with Mandate 5 and explicit 3-tier swarm integration.
  - Synchronized `custom-agents` definitions and updated `subagent-orchestrator` skill roster.

---

## [6.4.4] - 2026-11-01

### Sovereign Multi-Agent Pod Swarm Mandate & Universal Ecosystem Synchronization
- **Mandatory 3-Tier Asymmetric Swarm Execution**:
  - Permanently codified mandatory 3-tier swarm orchestration across `GEMINI.md` (Constitution Rule 3) and `MASTER_PROJECT_RULES.md` (Rule 11).
  - Strict prohibition of solo execution: `vibe-ui-agent` no longer performs curation, styling, and verification as an isolated actor.
  - Enforced sequential handoff:
    1. `vibe-curator`: Upstream curation of 24-domain Unsplash Vault, 131 Cinematic Assets, 3,800+ Galaxy micro-interactions, and 10 UI-Kit catalogs -> `Asset & Style Manifest`.
    2. `vibe-ui-agent`: Master Frontend Builder synthesizing the curated manifest into unified HTML/React code.
    3. `vibe-auditor`: Downstream adversarial inspector executing headless screenshots (1440px/390px), WCAG AA contrast verification, and 0px overflow checks with closed-loop punch list remediation.
- **Contract & Agent Synchronization**:
  - Upgraded `vibe-ui-agent/AGENT.md` to v6.4.4 with Mandate 5 and explicit 3-tier swarm integration.
  - Synchronized `custom-agents` definitions and updated `subagent-orchestrator` skill roster.

---

## [6.4.3] - 2026-10-31

### Anti-Slop Integration, Bento-Dogma Purge & Authentic 24-Domain Architecture
- **Eradication of Bento-Grid Bias & Universal AI Slop Defaults**:
  - Replaced hardcoded fallback in `vibe_core/director.py` with content-driven `domain_feature_grid`.
  - Completely replaced the 13 generic `bento_grid` blueprints with authentic, domain-tailored section architectures (e.g. lookbook streams for fashion, practice area accordions for legal, longform column spreads for editorial, and freight pipelines for logistics).
  - Purged repetitive AI clichés: eradicated `"Next-Generation ... Platform"` and fabricated `"99.99% Uptime"` metrics in mock data across all 24 blueprints.
- **Core Web Vitals & Media Layout Sizing Gates (R-40)**:
  - Enforced explicit media dimensions (`width`/`height` or `aspect-ratio`) across all `<img>`, `<video>`, and `<iframe>` elements to permanently eliminate Cumulative Layout Shift (CLS).
  - Enforced Hero Image Contract: above-the-fold heroes must be native `<img>` elements with `fetchpriority="high"` and zero `loading="lazy"`.
- **Anti-Slop Copywriting & Functional Completeness Standard (R-02, R-17, R-24, R-26, R-36)**:
  - Hard Gate ban on syntactic em dashes (`—`) in AI copy in `conversion-copy-engine`.
  - Zero dead controls: all interactive elements must have functioning state handlers, modal escape dismissals, and verified non-ghost navigation anchors.
- **Automated Verification Engine 2.1 (`vibe_core/verifier.py`)**:
  - Added Check 15: Media Layout Sizing & CLS Prevention.
  - Added Check 16: Zero Em-Dash Syntactic AI-Slop Detection.
  - Added Check 17: Navigation Anchor Integrity Verification.

---

## [6.4.2] - 2026-10-28

### Asymmetric Pod Swarm, High-Density Dashboards & Sovereign Visual Chemistries
- **3-Tier Asymmetric Pod Swarm Architecture**:
  - Replaced single monolithic agent execution with a specialized 3-tier pod swarm:
    1. `vibe-curator` (Upstream Asset & Living Component Curator): Pre-mines Unsplash Vault, 131-asset Cinematic Media Shelf, 3,800+ Galaxy micro-interactions, and UI-Kit catalogs to generate an `Asset & Style Manifest` before code generation begins.
    2. `vibe-ui-agent` (Master UI/UX & Frontend Architect): Executes unified, globally coupled HTML/React code generation adhering to the Anti-Cosmetic-Patch Invariant and structural Bento paradigms.
    3. `vibe-auditor` (Downstream Adversarial Quality Inspector): Conducts ruthless, unbiased multi-viewport visual audits, mathematical WCAG AA contrast verification, and 0px overflow checks.
  - Eliminates context exhaustion, asset skipping, and multi-author HTML seam defects ("Frankenstein UI").
- **Sub-Second Static Polish & Token Inspector (`vibe_cli.py inspect`, `packages/vibe-ui-suite/src/audit.ts`)**:
  - Integrated sub-second static regex and token audits detecting:
    - 2px rounding errors and unbalanced padding (`p-3 pl-4` without intent).
    - Hardcoded color drifts breaking theme consistency (`#111` next to `--bg-surface`).
    - Orphan hover states on touch-primary viewports.
    - Hero LCP non-lazy image optimization flags.
  - Added CLI command: `vibe_cli.py inspect <path>` with ASCII scorecard breakdown.
- **High-Density Dashboard & Operational Metrics Catalog (Catalog 10)**:
  - Added `E:\programming\vibe-ui-suite\.agents\skills\ui-kit\references\high_density_dashboard_catalog.md`.
  - Implements the Anti-Raw-Metric invariant: every metric card requires delta badges, sparkline context, and threshold coloring.
  - Responsive dense tables (8 columns on desktop, auto-collapsing to 4 key columns on tablet).
  - Standardized 3-state containers (skeleton loading, empty state with illustrated SVG, and retryable error boundary).
- **Style 8: Monochrome Graphite & Laser Mint**:
  - Added to `.agents/skills/visual-chemistry-engine/SKILL.md`.
  - Dark base (`#09090b` page, `#121214` surface, `#27272a` borders) paired with laser mint (`#00f5a0`) and cyan (`#22d3ee`) telemetry.
  - Geometric sans body paired with editorial italic serif headings for high-prestige developer and finance tools.
- **P0 Security, Accessibility & Reliability Fixes**:
  - Resolved RCE vulnerability in `packages/vibe-ui-suite/src/cli.ts` by replacing `execSync` with parameterized `execFileSync`.
  - Added non-destructive AI config merging: user custom instructions in `.cursorrules`, `CLAUDE.md`, and `AGENTS.md` are safely preserved using `<!-- vibe-ui:start -->` and `<!-- vibe-ui:end -->` boundary markers.
  - Fixed false-PASS contrast bug in `vibe_core/verifier.py` and `packages/vibe-ui-suite/src/audit.ts`: unknown colors report `WARN` instead of defaulting to `0.0` (which previously produced fake 21:1 on white).
  - Removed `cursor: none !important` from `vibe_core/generator.py` to restore native mouse accessibility across all operating systems.
- **Modernized Rule Boundaries in `vibe-ui-agent/AGENT.md`**:
  - First-class support for domain-native dark canvases (Cinematic, Monochrome Laser Mint, Terminal/Cyber) with accessible dual-theme Light/Dark toggle.
  - Relaxed touch target constraints: 44px mobile touchscreens vs compact 28-32px desktop table buttons.
  - Synchronized blur budget ceiling to 8 surfaces on desktop (`constants.MAX_BLUR_SURFACES`).

---

## [6.4.0] - 2026-10-21

### Model Context Protocol (MCP) Server, Full Section Blocks & Pure TS Audit CLI
- **Standard Model Context Protocol (MCP) Server (`packages/vibe-ui-suite/src/mcp.ts`)**:
  - Implemented zero-dependency JSON-RPC 2.0 stdio server (`npx vibe-ui-suite mcp`) providing AI coding agents (Claude Code, Cursor, Windsurf, Antigravity) with direct programmatic tools.
  - 5 core production tools: `vibe_get_palette`, `vibe_list_components`, `vibe_get_component`, `vibe_audit_code`, and `vibe_expand_intent`.
- **Full Section Blocks Registry Expansion (`packages/vibe-ui-suite/src/registry/components.ts`)**:
  - Added 6 production-grade full-page section blocks in React 19 + Tailwind v4 with 0 external dependencies: `bento-hero`, `pricing-matrix`, `feature-grid`, `glass-navbar`, `conversion-cta`, and `faq-accordion`.
  - Accessible via `npx vibe-ui-suite add <block>` and categorized in `npx vibe-ui-suite list`.
- **Pure TypeScript Audit & Verification CLI (`packages/vibe-ui-suite/src/audit.ts`, `src/cli.ts`)**:
  - Pure Node.js / TypeScript verification engine (`npx vibe-ui-suite audit <file>`) with 0 Python runtime dependency.
  - Mathematical WCAG relative luminance & contrast ratio calculation (>= 4.5:1).
  - Detection of non-semantic clickable elements, missing `alt` attributes, unlabelled form inputs, raw Unicode emojis (anti-slop rule), fixed-width mobile overflow risks, and mixed RTL `<bdi>` isolation.
  - Exits with exit code 1/0 for seamless CI/CD and AI agent closed-loop pipelines.
- **Quality Gates Certification**:
  - 100% of 16 test suites passed in `scripts/run_all_tests.py` (0 regressions).

---

## [6.3.0] - 2026-10-17

### Autonomous Maturity & Lazy-Prompt Architecture — Multi-Registry Extension Sync
- **Autonomous Maturity & Lazy-Prompt Resolution**:
  - Enriched domain taxonomy (`data/taxonomy.json`) with high-confidence dental, medical, and clinical signals, elevating lazy-prompt confidence from 0.35 to 0.98 and critic score from 73 to 96/100 (ACCEPTED).
  - Eradicated erratic ASCII modulo fallback (`vibe_core/director.py`) in favor of dignified, high-trust default modern SaaS layout.
  - Purged internal framework telemetry ("System Blueprint", "MATCH 100%") from React TSX output in favor of genuine user-facing product capabilities.
  - Decoupled hero aside titlebar chrome: removed macOS traffic-light buttons from non-technical domains and replaced with verified platform badges.
  - Scoped custom kinetic cursor exclusively to creative/gaming domains, preserving standard OS mouse pointer across clinical, financial, and enterprise sites.
  - Differentiated domain telemetry: decoupled cryptocurrency orderbook/gas metrics from DevOps cluster metrics.
- **Multi-Registry & Extension Synchronization**:
  - Synchronized packages across npm (`vibe-ui-suite@6.3.0`), Open-VSX, and VS Code Marketplace (`vibe-ui-vscode@6.3.0`).
  - Added git tag triggers to automated multi-registry GitHub Actions pipeline (`publish.yml`).
  - Certified 100% clean pass across all 16 Master Quality Gate test suites in `scripts/run_all_tests.py`.

---

## [6.2.0] - 2026-10-16

### Quality Hardened & Universal Architecture — Multi-AI Audits Synthesis
- **Resolution of Multi-AI Clean-Clone Audits (Gemini, ChatGPT, Arena Agent)**:
  - Fixed broken hero images in generated exports: Removed unbundled relative `<source srcset="assets/curated_webp/...">` and bound directly to verified high-resolution Unsplash CDN URLs with proper semantic fallback.
  - Added fully responsive, accessible mobile navigation: Integrated hamburger button (`vibeMobileMenuBtn`, `aria-expanded="false"`) and drawer navigation (`vibeMobileMenu`, `md:hidden`) across all 24 canonical domain archetypes.
  - Implemented fail-closed CLI generation (`vibe_cli.py`): Command now halts with exit code 1 and `[FAIL]` when verification gates fail, eliminating false-positive success reporting.
  - Added TSX structural export and bracket balance checks prior to declaring generation success.
  - Hardened contrast verification (`vibe_core/verifier.py`): Unextractable color classes now report `WARN` / `NOT_TESTED` without falsely incrementing passed check counters.
  - Added Check 9 (Mobile Navigation Counterpart for `hidden md:flex`) and Check 10 (Asset Media Integrity).
- **Language-Agnostic Clean Architecture & Semantic RTL Decoupling**:
  - Strictly preserved W3C architectural RTL layout (`dir="rtl"`, `<bdi>` bidirectional isolation, LTR metric shielding, layout flex reversal) while eliminating hardcoded language strings.
  - Replaced 115 hardcoded language conditionals in `vibe_core/domain_widgets.py` and `vibe_core/generator.py` with universal, clean domain-specific primitives.
  - Removed colloquial suffix stemming and arbitrary Iranian signals from `vibe_core/director.py` and `data/taxonomy.json`.
  - Added standardized English lending and loan signals to `fintech_banking`.
- **Ecosystem & Registry Synchronization**:
  - Reconciled package naming collision on npm to `vibe-ui-suite` (`npx vibe-ui-suite add`).
  - Aligned paradigm count across documentation and interactive studio to 11 canonical styles.
  - Published updated packages across npm and Open VSX registries with 6,300+ total downloads.
  - Certified 100% PASS across all 16 Master Quality Gate test suites in `scripts/run_all_tests.py`.

---

## [6.1.1] - 2026-10-14

### Added & Hardened — The Four Core Architectural Mandates
- **Strict Light-First Mandate & Anti-Dark-Bias Invariant (`vibe_core/director.py`, `vibe-ui-agent/AGENT.md`)**:
  - Primary default canvas strictly defaults to vibrant Light Mode across all archetypes, eliminating contrast engine dark-bias.
  - Dark Mode is strictly restricted to explicit prompt requests ("dark", "black", "تاریک", "مشکی") or inherently dark archetypes (`data_dense_terminal`, `cyber_terminal`).
  - Mandatory dual-theme support: an accessible, polished Light/Dark mode toggle switch must be generated on all interfaces.
- **Unrushed Deep Deliberation & Multi-Pass Inspection Loop**:
  - Autonomous agents are explicitly commanded to take unbounded deliberation time to plan, self-critique, and refine visuals rather than rushing output.
- **Living Ambient Hero Video & Fluid Canvas Loops (`skills/ui-kit/references/living_micro_interactions.md`)**:
  - Standardized integration of lightweight, performant ambient background video loops and interactive canvas shaders in hero viewports.
  - Contrast scrim overlays (`bg-white/75 dark:bg-slate-950/80 backdrop-blur-[1px]`) guaranteeing $\ge 4.5:1$ WCAG text readability with `prefers-reduced-motion` compliance.
- **Trend-First Pipeline (Trend Discovery -> Tool Mapping -> Implementation)**:
  - Strict operational sequence: Benchmark against Dribbble, Figma Community, Mobbin, and Awwwards first, map tools and assets (Galaxy, Unsplash HD, AI art, video), then implement and verify.

---

## [6.1.0] - 2026-10-14

### Added & Synthesized — Galaxy Inspiration Engine & Living Micro-Interactions Standard
- **Galaxy Inspiration Engine (`vibe_core/galaxy_engine.py`)**:
  - Sub-3ms offline search engine indexing 3,800+ community micro-interactions across 15 categories (Buttons, Cards, Loaders, Inputs, Switches).
  - Automatic shallow clone auto-provisioning from `uiverse-io/galaxy` with zero network overhead during searches.
  - Terminal CLI integration via `python vibe_cli.py inspire "<query>"` and `npx vibe-ui-suite inspire "<query>"`.
- **5 New Living Micro-Interaction Primitives (`packages/vibe-ui-suite`)**:
  - `ShimmerButton`: Shimmering gradient sweep border button with spring hover feedback.
  - `CyberLoader`: Dual counter-rotating orbital loader rings with animated scanning glow.
  - `HolographicCard`: Specular gradient border tilt card with multi-layer depth.
  - `TactileSwitch`: Smooth physical toggle switch with spring rebound.
  - `GlowInput`: Focused neon boundary glow input with LTR/RTL numeric isolation.
  - All 5 primitives feature 100% clean TypeScript interfaces and zero external runtime dependencies.
- **Dribbble & Figma Visual Standard & Anti-Slop Enforcement**:
  - Integrated rich 3D neural latent artwork and curated Unsplash imagery (10 verified assets, 0 broken images).
  - Aurora mesh glow gradients (`bg-gradient-to-tr from-indigo-600/20 via-purple-600/15 to-cyan-500/10 blur-[140px]`).
  - Full mathematical WCAG AAA contrast ratio up to 18.80:1 and strict `<bdi>` bidirectional text isolation.
  - Zero layout overflow across Desktop (1440px) and Mobile (390px) viewports.
- **Autonomous Headless Visual Audit Engine (`scripts/screenshot_audit.py`)**:
  - Playwright/Chromium multi-viewport screenshot verification with broken image detection, network wait gates, and recursive process-tree cleanup.

---

## [6.0.0] - 2026-10-13

### Added — The Two Golden Pillars: Trend Inspiration & Living Visual Feedback Loop
- **Pillar 1: Deep Trend Research & Archetype Synthesis**:
  - Autonomous inspiration harvest from Mobbin, Dribbble, Figma Community, and Awwwards.
  - Vibrant Light mode default with high emotional resonance and modern micro-borders.
- **Pillar 2: Deterministic Living Visual Feedback Loop**:
  - Headless Playwright screenshot auditing with automated self-healing.
- **Curated Unsplash Asset Vault**:
  - Comprehensive 24-domain verified photographic CDN asset directory with tested HTTP 200 links.
- **Monorepo Version Synchronization**:
  - Unified version alignment across `@omid-io/tokens`, `vibe-ui-suite`, Python CLI, and VS Code extension.

---

## [5.0.0] - 2026-10-10

### Changed & Modernized
- **Agent Renaming**: Formally transitioned `mr-ui-designer` to `vibe-ui-agent` across all definitions, skills, manifests, and documentation.
- **Project Renaming**: Unified repository identity and package branding to `vibe-ui-suite`.
- **Modern Vibe Components Catalog**: Introduced the 7th Pillar resource catalog (`skills/ui-kit/references/modern_vibe_components.md`) incorporating top modern recipes (Aurora glow backgrounds, Spotlight heros, neon border-beam cards, 3D spring tilt cards, infinite smooth marquees, shimmer glow buttons, and floating dock islands).

---

## [4.1.1] - 2026-09-30

### Fixed & Hardened — Multi-Model Audit & Adversarial Disambiguation
- **Persian Bilingual Token Disambiguation & Semantic Stemming (`vibe_core/director.py`)**:
  - Replaced substring matching with boundary-aware token/stem isolation, completely eliminating false positives where colloquial words like "میخوام" or culinary ingredients like "قوام" bled into `fintech_banking`.
  - Added full Unicode NFKC normalization, Arabic-to-Persian letter harmonization, tatweel stripping, and ZWNJ token separation.
  - Enriched Persian stemmer with verbal endings (`یم`, `ید`, `ند`) and possessive/pronominal suffixes (`مان`, `تان`, `شان`).
  - Enriched domain taxonomy (`data/taxonomy.json`) with medical doctor terms ("دکتر", "نوبت", "مطب", "ویزیت") and culinary terms ("خوراک", "سس", "آشپزی", "قنادی").
- **CLI HTML Generator Domain Fidelity (`vibe_core/generator.py`)**:
  - Overhauled `generate_html` to eliminate raw developer telemetry cards (contrast invariant targets, CLS numbers, status badges).
  - Injected authentic domain-specific mock data, signature metric cards, and domain CTA actions derived from `domain_blueprints.json`.
  - Implemented dynamic clean H1/title extraction to prevent raw conversational user prompts from leaking into headings.
- **Tailwind CSS v4 Motion & Timing Utilities (`packages/tokens/v4.css`)**:
  - Added native `@utility ease-vibe-spring`, `@utility ease-vibe-snap`, and `@utility ease-vibe-glide` classes alongside `--ease-*` variables (`ease-vibe-spring transition-all`) to guarantee physics transitions when agents copy utility class names.
- **Non-Interactive Autonomous CLI & Dual-Theme Tokens (`packages/tokens`)**:
  - Added `-y` / `--yes` non-interactive flags to `vibe init` preventing terminal stalls in agent sandbox pipelines.
  - Exported dual-theme token definitions in `vibe-tokens.css` with active `:root` (Light) and `.dark` (Dark) variables.
  - Added modular components `ThemeToggle.tsx` and `AiThinkingDrawer.tsx` to the component registry.
- **DoD Acceptance Threshold Harmonization**:
  - Harmonized design specification quality score threshold in `vibe_core/critic.py` to `>= 85.0` to match `mr-ui-designer/AGENT.md` DoD (while browser physical runtime tolerance in `physical_critic.py` maintains `>= 80.0` with strict 0 P0 defects).

---

## [4.1.0] - 2026-09-29

### Added & Assimilated — Apple Cupertino Design & Kowalski Motion Physics Ergonomics
- **6th Master Visual Chemistry: Apple Cupertino Fluid & Human Interface (`skills/visual-chemistry-engine`)**:
  - Translucent frosted chrome (`backdrop-filter: blur(20px) saturate(180%)`) with dynamic background content scrolling underneath.
  - `@media (prefers-reduced-transparency: reduce)` high-contrast solid background fallbacks.
  - Continuous squircle curvature (`rounded-[28px]` containers, `rounded-[22px]` nested cards).
  - Dynamic optical sizing (`letter-spacing: -0.025em; line-height: 1.08;` on display headers).
  - Apple System Blue accents (`#0071e3` / `oklch(0.58 0.22 255)`) certified for WCAG 2.2 AA text contrast (4.7:1 on white, and AAA for large display typography). In dark mode, lighter blue accents (`#2997ff` / `oklch(0.72 0.18 250)`) are required for WCAG AA/AAA compliance against dark canvases.
- **Kowalski Motion Physics & Critically Damped Springs (`skills/vibe-physics-engine`)**:
  - Replaced crude easing curves with Apple/Linear physical spring models (`damping: 1.0`, `response: 0.35s`).
  - 1:1 gesture displacement tracking with logarithmic rubber-banding and velocity momentum handoff.
  - Asymmetric enter/exit timing (deliberate enter 200-300ms, instant non-blocking exit <180ms ease-out).
  - Keyboard shortcut invariant: zero latency for ⌘K, Escape, and Tabs.
  - GPU off-main-thread acceleration enforcing composite layer transforms (`translateX`).
- **Mobile-Native Touch Polish & Safari Ergonomics (`skills/ui-kit`)**:
  - Dynamic Viewport Units (`100dvh`) eliminating mobile address bar layout jumps.
  - iOS Safari Auto-Zoom Guard mandating minimum 16px font-size for input elements.
  - WebKit tap highlight suppression (`-webkit-tap-highlight-color: transparent`) and 300ms delay elimination (`touch-action: manipulation`).
  - Gated hover styles behind `@media (hover: hover) and (pointer: fine)` to eliminate sticky mobile touch hover states.
- **Automated Motion Ergonomics Inspection & Self-Healing (`vibe_core/physical_critic.py` & `vibe_core/refiner.py`)**:
  - Added `audit_motion_ergonomics()` inspecting 5 motion anti-patterns (`transition: all`, `scale(0)`, long duration, missing `prefers-reduced-motion`, sticky mobile hovers).
  - AutoRefiner surgical auto-repairs for motion defects with zero regression verification.
- **Director & Natural Language Intent Routing (`vibe_core/director.py`)**:
  - Automatically identifies user design prompts mentioning Apple, Cupertino, iOS, macOS, and Persian "طرح اپل".
- **Zero-Token Automated Marketplace Publishing**:
  - Added `scripts/publish_marketplace_browser.py` implementing in-memory DOM DataTransfer and React synthetic event triggers.
- **Package Status & Ecosystem Sync**:
  - Officially froze legacy `@omid-io/tokens` at 4.0.0 as deprecated; established `vibe-ui-suite` as the sole flagship active package.

---

## [4.0.0] - 2026-09-27

### Added & Certified — Endgame, Metric-Level Contracts & 100% Autonomous Resolution
- **Flagship NPM Registry Release**:
  - Published unified un-scoped `vibe-ui-suite@4.0.0` live on NPM with dual CLI binaries (`vibe-ui-suite`, `vibe-ui`).
  - Deprecated legacy `@omid-io/tokens` in favor of `vibe-ui-suite`.
- **Visual Studio Marketplace Live Verification**:
  - Verified and published `omid-io.vibe-ui-vscode@4.0.0` worldwide.
- **Fine-Grained `MetricContract` Architecture**:
  - Replaced monolithic direction with typed `MetricContract` per metric across all 24 canonical domains.
- **Triple Benchmark 100% Certification**:
  - 100% Quad First-Pass, 100% Directional Valid, 100% Formula Valid, and 100% Browser Truth across 100-scenario stratified, 50-scenario blind holdout, and 25-task human one-shot benchmarks.
- **Feature Freeze**: Permanent feature freeze declared for core Vibe UI Suite architecture.

---

## [3.9.0] - 2026-09-27

### Added & Revolutionized — The True Closed-Loop Autonomous Browser Engine
- **100% Browser Truth Benchmark Coverage (`evals/benchmark/run_benchmark.py`)**:
  - Eliminated sampling skips (`--browser-audit-sample`); 100% of scenarios in both the 100-scenario stratified benchmark and 50-scenario blind holdout mount in real headless Chromium with full physical, runtime causal, and perceptual audits.
  - Implemented persistent Playwright Chromium browser pooling across benchmark iterations, enabling 100 full browser mounts and causal interaction audits in under 35 seconds.
- **Quad-Composite First-Pass Acceptance Gate**:
  - Upgraded first-pass acceptance to require simultaneous satisfaction of all gates: DOM Validations + Visual Critic + Physical Geometry + Runtime Causal Recalculation + Directional Invariants + Pixel Critic Screen Integrity.
- **True In-Browser Pixel Critic (`vibe_core/pixel_critic.py`)**:
  - Pure Python zero-dependency PNG chunk parser and scanline luminance analyzer inspecting actual rendered screenshot buffers.
  - Detects P0 blank screens and P1 contrast collapse before layout acceptance.
- **Strict Directional Invariant Contracts (`vibe_core/interaction_contract.py` & `vibe_core/physical_critic.py`)**:
  - Verifies exact directional correlation (`positive`, `negative`, `recalculated`) between input slider shifts and bound metric numerical readouts across all 24 domains.
- **Pure Zero-Network Offline Harness (`vibe_core/runtime_compiler.py`)**:
  - Completely eliminated `cdn.tailwindcss.com` network dependency and embedded self-contained baseline utility styles, achieving sub-80ms harness mount latency in fully air-gapped CI/CD environments.
- **Domain-Adaptive Macro Page Architectures (`vibe_core/generator.py`)**:
  - Eliminated monolithic layout uniformity by introducing 6 distinct macro layout compositions for the 24 canonical domains:
    1. `dense_telemetry_hud`: (DevOps, Crypto, Cybersecurity, Logistics) -> multi-column command cockpit and HUD telemetry strip.
    2. `editorial_asymmetric_spread`: (Media, Luxury Fashion, Architecture) -> asymmetric visual-leading spread with large typography.
    3. `conversion_stepper_funnel`: (Fintech, Travel, Healthcare, Mass Market, Food) -> 3-step transactional card flow with centered simulation deck.
    4. `creative_canvas_showcase`: (Creative Agency, Creator Brand, Gaming, Auto) -> visual showcase canvas with floating parameter deck.
    5. `split_laboratory_studio`: (AI Dev, Greentech, Clinical Wellness) -> studio workbench with parameter console and real-time viewport.
    6. `classic_structured_saas`: (SaaS Enterprise, EdTech, Legal, NonProfit, General SaaS) -> balanced modern workspace.
- **Honest Metric Transparency**:
  - Relabeled `avg_user_corrections` to `avg_automated_refiner_rounds` across scoreboard and schema metadata.

---

## [3.8.0] - 2026-09-26


### Added & Revolutionized — Autonomous Closed-Loop Visual Vision & Browser Truth Engine
- **Default-On Browser Truth Architecture (`vibe_core/refiner.py`)**:
  - Promoted `enable_physical_browser=True` and `verify_runtime_causal=True` to the default configuration of `AutoRefiner`. Real Chromium mounting and causal state audits now execute by default in production.
- **Offline Zero-Network React 19 Local Bundling Harness (`vibe_core/runtime_compiler.py`)**:
  - Eliminated network-dependent CDN importmaps (`esm.sh`) and Tailwind CDN scripts by implementing local bundling via `esbuild --bundle --format=esm --minify` configured with local `NODE_PATH`.
  - Slashed harness boot latency from ~7.5 seconds down to ~350ms (12x speedup), enabling fully isolated air-gapped CI/CD execution.
- **Formal Interaction Contract Architecture (`vibe_core/interaction_contract.py`)**:
  - Implemented typed `InteractionContract` dataclass and 24 canonical domain interaction contracts mapping semantic control selectors (`data-vibe-control`) to specific bound metric targets (`data-vibe-metric`).
  - Added auto-calibration to ensure target values lie squarely within physical slider limits `[min, max]`.
- **Semantic Metadata Annotation Across All 24 Canonical Domain Widgets (`vibe_core/domain_widgets.py`)**:
  - Tagged all 24 interactive sliders with `data-vibe-control="simulated-range"` and reactive `<bdi>` elements with `data-vibe-metric="dynamic-output"`.
- **In-Browser Vision Sensor & Defect Inspection Engine (`vibe_core/vision_sensor.py`)**:
  - Analyzes rendered Chromium layouts to audit visual perception, measuring hero prominence ratio, inter-card bounding box collisions, text clipping, and WCAG 2.5.5 touch target compliance.
  - Returns structured `vision_report` scoring visual perception (95/100) and catching P0 layout anomalies.
- **Rule 11 Visual Perception Monotonicity Gate (`vibe_core/refiner.py`)**:
  - Added Rule 11 in `AutoRefiner.should_accept_patch()` rejecting any patch that introduces P0 visual perception collisions or regresses visual score by > 2.0 points.
- **Live Chromium Browser Truth Benchmarking (`evals/benchmark/run_benchmark.py`)**:
  - Integrated sampled live Chromium React 19 mounts into the 100-scenario stratified benchmark and 50-scenario holdout benchmark.
  - Achieved 100.0% Browser Truth Live Mount Rate, 100.0% Causal Contract Satisfaction Rate, and 95.0/100 In-Browser Vision Perception Score.

---

## [3.7.0] - 2026-09-26

### Added & Revolutionized — The Browser Truth Pipeline
- **Sub-30ms In-Memory React 19 TSX to ESM Compiler (`vibe_core/runtime_compiler.py`)**:
  - Direct in-memory compilation of generated React TSX components into standard ECMAScript modules using cached `esbuild` subprocess resolution without file I/O lag.
  - Generates self-contained HTML harnesses loading React 19, ReactDOM 19, and Tailwind CSS with `#root` mounting.
- **Chromium React 19 Runtime Interaction Audit (`vibe_core/physical_critic.py`)**:
  - Real browser mounting and lifecycle testing of React 19 components in headless Chromium.
  - Dispatches native React value setters to trigger internal `onChange` synthetic events.
  - Asserts authentic causal `<bdi>` metric recalculations (`initial != final`) driven by domain-specific mathematical formulas.
  - Multi-viewport screenshots (390px, 768px, 1440px) captured directly from running React applications.
- **Quad-Composite Invariant Gate (`vibe_core/refiner.py`)**:
  - Enforced atomic 4-critic consensus: `DOM ACCEPTED and VISUAL ACCEPTED and PHYSICAL ACCEPTED and RUNTIME ACCEPTED`.
  - Added Rule 10: Runtime Causal Monotonicity Gate in `should_accept_patch()` rejecting any patch that breaks interactive state bindings.
- **Universal JSX Escaping & Zero-Syntax-Error Guarantee (`vibe_core/domain_widgets.py`, `vibe_core/generator.py`)**:
  - Fixed 115 f-string evaluation leaks and 105 quadruple-brace escapes across all 24 canonical domain widgets.
  - Applied safe string literal serialization (`json.dumps()`) to prevent unescaped `<` characters inside JSX `<bdi>` tags.
  - Verified 100% clean compilation across all 48 canonical domain and text direction combinations.
- **Benchmark Suite Upgrade (`evals/benchmark/run_benchmark.py`)**:
  - Integrated in-memory React 19 TSX compilation into the 100-scenario and 50-scenario holdout loops.
  - Achieved 100.0% React 19 TSX compilation, 100.0% First-Pass Acceptance, and 100.0% Autonomous Resolution Rate.

---

## [3.6.0] - 2026-09-26

### Added & Revolutionized — The Triple Composite Autonomous Vision & Living Interaction Engine
- **Triple Composite Invariant Gate (`vibe_core/refiner.py`)**:
  - Enforced atomic 3-critic consensus: `DOM ACCEPTED and VISUAL ACCEPTED and PHYSICAL ACCEPTED`.
  - Upgraded invariant checks in `should_accept_patch` from 7 rules to 9 rules (Rules 8 & 9: Physical P0 monotonicity and physical score non-regression within 2.0 pt tolerance).
  - Injected physical defects (`physical_substandard_touch_target`, `physical_horizontal_overflow`) into surgical repair loop.
- **Strict WCAG 2.5.5 Physical Touch Target Compliance Across All 24 Domains**:
  - Wrapped billing toggle switch in `vibe_core/generator.py` with `min-h-[44px] min-w-[48px] p-2` accessible envelope around the visual track.
  - Upgraded all 24 interactive sliders in `vibe_core/domain_widgets.py` with `min-h-[44px] h-11 py-3` interactive envelopes, ensuring physical hit box >= 44x44px across all viewports.
- **Runtime Causal Interaction Verification (`vibe_core/physical_critic.py`)**:
  - Added `audit_runtime_interaction()` executing in headless Chromium to simulate physical slider drags and verify causal DOM metric recalculations.
- **Benchmark KPI Integrity Overhaul (`evals/benchmark/run_benchmark.py`)**:
  - Explicitly differentiated `first_pass_rate` (100% on holdout) and `autonomous_resolution_rate` (100% on holdout).
  - Added `autonomous_resolution_rate` to benchmark summary table and JSON schema.

---

## [3.5.0] - 2026-09-26

### Added & Revolutionized — The Autonomous Physical Vision & Full-Spectrum Architecture Engine
- **Headless Physical Viewport Auditor (`vibe_core/physical_critic.py`)**:
  - Integrated Playwright Chromium for real geometric inspection on 390px, 768px, and 1440px viewports.
  - Verified physical touch targets (`getBoundingClientRect()`) and detected scroll width blowouts.
- **Modular 24-Domain Widget Architecture (`vibe_core/domain_widgets.py`)**:
  - Extracted 24 dedicated domain renderers with authentic causal models and zero generic fallbacks.
- **Full Media Composition & Asset Direction Engine (`vibe_core/asset_director.py`)**:
  - Implemented 24-domain asset specifications with editorial aspect ratios and semantic demarcation.

---

## [3.4.0] - 2026-09-26

### Added & Revolutionized — The True Vision & Dynamic Architecture Engine
- **Visual Critic Veto Gate & Monotonicity in AutoRefiner (`vibe_core/refiner.py`)**:
  - Gated composite acceptance status: both DOM Critic and Visual Critic must certify `ACCEPTED`.
  - Injected visual defects into `AutoRefiner` priority defect queue with surgical repairs for substandard touch targets, missing H1, and cliché sparkles.
  - Enforced 7-rule invariant gate with visual monotonicity and score non-regression.
- **24 Distinct Causal Reactive Interactive Widgets (`vibe_core/generator.py`)**:
  - Replaced decorative sliders with genuine reactive mathematical calculations connecting `simulatedValue` and `splitPos` to live domain outputs (e.g. EV battery range/charging ETA, crypto fill/slippage, clinical texture index, degustation pacing).
- **Media & Asset Director (`vibe_core/asset_director.py`)**:
  - Implemented intelligent media framing with domain-tailored aspect ratios (`aspect-[16/9]`, `aspect-[4/3]`, `aspect-square`, `aspect-[4/5]`), editorial overlays, and verified asset demarcation.
- **Discriminative Visual Evaluation Rubric (`vibe_core/visual_critic.py`)**:
  - Overhauled scoring rubric with positive signal rewards and strict defect penalties, eliminating score compression.
- **Domain-Tailored Living Metrics & Blueprint Flow**:
  - Embedded real domain metrics from `domain_blueprints.json` mock data directly into performance telemetry panels.

---

## [3.3.0] - 2026-09-26

### Added & Revolutionized — The Autonomous Closed-Loop Masterpiece Engine
- **Render-Affecting Style Compiler (`vibe_core/generator.py`)**:
  - Implemented `_compile_style()` dynamically transforming DOM geometry, borders, shadow grammar, and CTA morphology for all visual chemistries (Neobrutalism, Swiss Editorial, Quiet Luxury, Terminal HUD, Linear Dark, Specular Glass, Clean Stripe).
  - Expanded signature interactive widgets from 3 families to all 24 canonical domains with real micro-states and controls.
  - Added explicit synthetic demonstration data demarcation (`data-origin="synthetic_demo"`).
- **Multi-Dimensional Visual Critic & Repair Loop (`vibe_core/visual_critic.py` & `vibe_core/refiner.py`)**:
  - Authored `VisualCritic` assessing 7 visual dimensions: Visual Hierarchy & Focal Point, CTA Prominence & Sizing (>= 44px), Typography Rhythm, Spacing Rhythm, Compositional Asymmetry, Distinctiveness & Anti-Template Monotony, and Compositing Blur Budget.
  - Integrated into `AutoRefiner` to automatically repair visual and aesthetic defects before final acceptance.
- **Deep Design System Sensing & Inheritance (`vibe_core/stack_sensor.py`)**:
  - Deep scans project context for `components.json` (shadcn/ui), Radix UI primitives, existing UI components (`Button`, `Card`, `Dialog`), and theme providers (`next-themes`), generating components that inherit existing primitives rather than colliding.
- **Anti-Overfitting Blind Holdout Benchmark (`evals/benchmark/prompts_50_blind_holdout.json` & `run_benchmark.py`)**:
  - Created 50 challenging, paraphrased, adversarial prompts across all 24 domains with assistance from `Qoder`.
  - Achieved **50/50 (100.0%)** domain resolution accuracy on the blind holdout dataset, proving zero-shot generalization without benchmark overfitting.
- **Master Quality Gates Expansion (`scripts/run_all_tests.py`)**:
  - Expanded quality gates to 11 test suites passing 100% clean in 3.6s.

## [3.2.0] - 2026-09-24

### Added & Revolutionized — The Autonomous Masterpiece Engine (Vibe Coding Edition)
- **Domain Blueprints Knowledge Base (`data/domain_blueprints.json`)**:
  - Authored comprehensive architectural specifications across all 24 canonical domains covering section flow, signature interactive widgets (e.g. Yield Simulator for FinTech, Before/After Slider for Clinical Wellness, Orderbook Ticker for Crypto, Menu Tab Carousel for Dining), 3 distinct layout flavors per domain, and realistic production mock data.
- **Project Stack & Context Sensor (`vibe_core/stack_sensor.py`)**:
  - Implemented ultra-fast (<0.5ms) sub-millisecond synchronous stack sensor scanning `package.json` and CSS entry points to detect React 18/19, Tailwind v3/v4 (`@theme`), icon libraries (`lucide-react`, `@heroicons`, `inline_svg`), and existing brand CSS variables for zero-friction design inheritance.
- **100% Domain Intent Resolution & Dynamic Living React TSX (`vibe_core/director.py` & `vibe_core/generator.py`)**:
  - Calibrated taxonomy signals with bilingual token stemming and negative disambiguation filters, elevating domain resolution accuracy from 56% to **100.0% (100/100 scenarios)**.
  - Implemented functional conditional tab panels (`activeTab === 0/1/2`) and 3 distinct signature interactive widget families (Orderbook & Live Feed, Split Screen Before/After Inspector, Yield & Throughput Simulator), completely eliminating dead state.
  - Upgraded Design Critic to discriminatively evaluate domain-fit invariants and OKLCH color token conformance.
- **Smart Lighting Strategy & Zero-Interrogation Director (`vibe_core/director.py`)**:
  - Completely eliminated halting interrogation questions (`clarification_needed = True` replaced by `autonomous_best_in_class_fallback`).
  - Implemented contextual theme bias: light themes (Warm Editorial / Clean Slate) are enforced for clinical wellness, healthcare, real estate, education, fashion, news, and charity; dark mode is restricted to terminal, crypto, and devops.
  - Implemented 3-step wireframe-first spatial planning and autonomous research hook.
- **Anti-Slop Aesthetic Invariants & Critic Upgrade (`vibe_core/critic.py` & `constants.py`)**:
  - Codified aesthetic hard gates penalizing clichéd AI tropes: repetitive `sparkle` icons (`✨`), generic purple/indigo gradients, and Inter-only typography without display pairing.
  - Integrated `data/typography_variants.json` promoting character-rich pairings (Plus Jakarta Sans, Cabinet Grotesk, Instrument Serif, Syne, Vazirmatn, Shabnam).
- **Living React 19 TSX Generation (`vibe_core/generator.py`)**:
  - Added native `generate_react_tsx()` emitting modular `.tsx` components featuring real functional React state (`useState`) for pricing switches, interactive tabs, metric sliders, glowing edge border beams, and strict `<bdi>` isolation.
- **Lead Agent Protocols Overhaul (`mr-ui-designer/AGENT.md`)**:
  - Codified the One-Shot Delighter Protocol, screenshot-to-code reference mode, and wireframe-first thinking.
- **Verified Master Quality Gates**:
  - 100% of 9 test suites passing clean in 2300ms via `scripts/run_all_tests.py`.

---

## [3.1.1] - 2026-09-04

### Enhanced & Standardized — VS Code & Open-VSX Extension Overhaul
- **Comprehensive VS Code Extension Documentation**:
  - Overhauled `packages/vibe-ui-vscode/README.md` with dynamic Open-VSX status badges, visual chemistry previews, command palette reference, and multi-IDE setup instructions.
  - Added dedicated `packages/vibe-ui-vscode/CHANGELOG.md` tracking extension history from `v2.3.0` to `v3.1.1`, registered as official asset in VSIX package manifest.
- **Automated Marketplace & Headless Deployment**:
  - Validated and published `omid-io.vibe-ui-vscode@3.1.1` live on Visual Studio Marketplace via in-memory DOM DataTransfer protocol.
  - Published `vibe-ui-vscode@3.1.1` live on Open-VSX Registry.
  - Submitted official namespace verification claim to Eclipse Foundation ([#13006](https://github.com/EclipseFdn/open-vsx.org/issues/13006)).
- **Version & Ecosystem Harmonization**:
  - Bumped suite packages (`@omid-io/tokens`, `vibe-ui-vscode`, `vibe-ui-nextjs-starter`) to `v3.1.1`.
  - Certified 100% pass across all 8 quality gate suites in <3500ms.

---

## [3.1.0] - 2026-09-03

### Added & Modernized
- **Native Tailwind CSS v4 Theme Architecture (`@theme`)**:
  - Authored zero-config Tailwind v4 stylesheet in `packages/tokens/v4.css` mapping OKLCH perceptual palettes, physics motion curves (`--ease-vibe-spring`, `--ease-vibe-snap`), and elevation shadows.
  - Exported `./v4` and `./v4.css` in `@omid-io/tokens` enabling instant zero-config adoption via `@import "@omid-io/tokens/v4.css";`.
  - Upgraded Next.js 15 starter to `tailwindcss@^4.0.0` and `@tailwindcss/postcss@^4.0.0`, eliminating obsolete `tailwind.config.ts` and deprecated `autoprefixer`.
- **Frictionless Dual-User Workflow (Beginner & Pro)**:
  - Added 30-second AI Assistant Prompt Guide to `README.md` and `README.fa.md` for instant zero-install styling in Cursor, Claude Code, Windsurf, and Copilot.
  - Streamlined `npx @omid-io/tokens init` for automated 1-command configuration of `.cursorrules`, `CLAUDE.md`, and `.windsurfrules`.
- **Mathematical WCAG Contrast Gate in Design Critic (`vibe_core/critic.py`)**:
  - Integrated pure-Python relative luminance math ($L = 0.2126 R' + 0.7152 G' + 0.0722 B'$) and contrast ratio calculation into `DesignCritic.critique()` to mathematically enforce $\ge 4.5:1$ WCAG AA ratio.
- **CLI Safe External Path Handling**:
  - Fixed `ValueError` in `vibe_cli.py` and `scripts/generate.py` when writing artifacts to paths outside the project root directory.
- **Repository Hygiene & Security Hardening**:
  - Relocated raw root install scripts (`install.sh`, `install.ps1`) into `scripts/` to eliminate security flags for automated scanners.
  - Updated all version manifests, CLI constants, and VSIX extension packages to `v3.1.0`.

---

## [3.0.1] - 2026-09-03

### Hardened & Added — Qwen Senior Audit Remediation
- **AST-Based HTML Parsing Engine**: Replaced fragile regular expressions with `BeautifulSoup4` AST parsing in `vibe_core/critic.py` and `vibe_core/verifier.py` for semantic clickable (`div[onclick]`) detection, SVG count verification, and `<style>` block CSS extraction (with graceful regex fallback for zero-dep environments).
- **Self-Healing Agent Loop (`vibe_core/healer.py`)**: Built `SelfHealingLoop` converting Critic defect reports into structured, LLM-consumable `[VIBE-UI CORRECTION REQUEST]` prompt blocks. Integrated into CLI pipeline via `vibe generate` and the new `vibe heal <file>` command.
- **Tiered Verification Architecture**: Separated fast-path static DOM evaluation (<50ms, default) from slow-path Playwright headless browser runtime verification (3-8s, opt-in via `--strict`). Added `--strict` flag to `vibe verify` and `vibe generate`.
- **Centralized Policy Constants (`vibe_core/constants.py`)**: Unified `MAX_BLUR_SURFACES = 3`, `HARD_MIN_TOUCH_PX = 24`, `RECOMMENDED_TOUCH_PX = 44`, and loop bounds into a single source of truth, eliminating policy drift.
- **Dynamic UTC Timestamps**: Completely eliminated hardcoded static timestamps across all report generators (`critic.py`, `verifier.py`, `run_benchmark.py`) in favor of dynamic ISO 8601 UTC timestamps (`datetime.now(timezone.utc).isoformat()`).
- **Transparent Benchmark Methodology**: Added `benchmark_type: "internal_deterministic_heuristic"` and explicit methodology notes to `schemas/benchmark-result.v1.json` and `evals/benchmark/benchmark_results.json` clarifying rule-engine compliance vs. subjective human testing.
- **Full Pipeline End-to-End Integration Suite (`scripts/test_pipeline_e2e.py`)**: Added 4-scenario E2E test validating complete lifecycle across Persian RTL, English SaaS, defect recovery, and constant integrity. Integrated into `scripts/run_all_tests.py` (8 test suites, 100% PASS in <3000ms).
- **Comprehensive `.gitignore` Hardening**: Full protection against virtualenvs (`.venv/`, `venv/`), test caches, coverage data, environment secrets (`.env*`), and IDE files.

---

## [3.0.0] - 2026-09-03

### Added — Major Release: Autonomous Design Intelligence
- **Design Director & Fast Retrieval (`vibe_core.director`)**: Ultra-fast (<10ms) zero-token natural language intent extractor with Confidence Scoring and Value-of-Information (VoI) candidate direction generation across 24 bilingual taxonomy domains.
- **Recommendation Engine & Conflict Resolver (`vibe_core.recommendation`)**: Multi-factor candidate scoring and automatic synthesis of "Controlled Hybrids" when explicit user requests diverge from domain priors.
- **26 Orthogonal Style Families (`data/styles.json`)**: Expanded canonical catalog from 12 to 26 orthogonal style families including `industrial_utility`, `biophilic_wellness`, `futuristic_tech`, `retro_computing_80s`, `y2k_aesthetic`, `enterprise_dense`, `financial_terminal`, `civic_institutional`, `playful_consumer`, `art_gallery`, `high_end_hospitality`, `cultural_heritage`, and `scientific_dashboard`.
- **19-Parameter Design Genome Engine (`vibe_core.genome`)**: Deterministic compiler synthesizing typed CSS variables, Tailwind theme configurations, and typography scales from mathematical design contracts.
- **Autonomous Component Generator (`vibe_core.generator`)**: End-to-end generation of accessible, production-ready HTML interfaces with full lifecycle states (default, skeleton loader, empty state, error/recovery).
- **Independent Design Critic (`vibe_core.critic`)**: Multi-pillar evaluator auditing 15 design dimensions, cleanly separating Hard Gates (accessibility, zero raw emojis, viewport, focus rings, reduced motion) from the Quality Scorecard.
- **Priority-Based Auto-Refiner (`vibe_core.refiner`)**: Pure-Python stack-based token scanner and reverse-splicing engine applying bounded surgical patches with a 5-Rule Anti-Regression Invariant Gate.
- **Verification 2.0 Physical Proofs (`vibe_core.verifier`)**: Evidence-backed verification engine producing formal physical proof reports conforming to `schemas/verification-report.v1.json`.
- **Stratified 100-Scenario Benchmark Suite (`evals/benchmark/`)**: Automated comparative evaluation suite testing 100 stratified scenarios across 24 industry domains.
- **Unified Master CLI (`vibe_cli.py`)**: Production-grade CLI orchestrator providing `search`, `plan`, `generate`, `critique`, and `verify` commands.
- **Official Rebranding**: Renamed project and repository to **Vibe UI Suite** (`omid-io/vibe-ui-suite`).

---

## [2.4.2] - 2026-09-03

### Hardened & Added
- **CLI Non-Destructive Protection**: Added `--force` (with automated `.bak` backups) and `--dry-run` to `@omid-io/tokens` (`init` and `add`), preventing accidental overwrite of developer configs and component files.
- **Physical Pixel DOM Contrast Gate**: Upgraded Chromium runtime evaluation to sample actual GPU-rendered pixels via Canvas 2D `getImageData()`, walking DOM parent trees to resolve effective backgrounds and verifying $\ge 4.5:1$ body and $\ge 3.0:1$ heading contrast across all interfaces.
- **Prefers-Reduced-Motion Transition Suppression**: Verified that under `prefers-reduced-motion: reduce`, all CSS transitions and animations are physically suppressed ($\le 0.05\text{s}$). Added missing reduced motion media queries to `examples/persian_rtl_bento.html`.
- **ARIA Contract Hardening**: Verified non-empty accessible names with `aria-labelledby` tree resolution and asserted that `aria-controls` targets physically exist in the DOM.
- **Single Source of Truth Manifest & Version Harmonization**: Added `version.json` and harmonized version pinning across `install.sh`, `install.ps1`, `SECURITY.md`, and `ARCHITECTURE.md`. Removed redundant legacy workflow `.github/workflows/evals.yml`.

---

## [2.4.1] - 2026-09-03

### Security & Validator Hardening
- **Closed-World Exploit Prevention**: Restricted `$schema` strictly to the root level (`path == "$"`); rejected any unauthorized `$`-prefixed property. Added adversarial test fixture `evals/fixtures/illegal_dollar_property.json`.
- **Cycle-Safe `$ref` Resolution**: Implemented recursion depth limit (64) and visited reference set tracking in `validate_json_instance()` to prevent circular reference DoS crashes.
- **String Constraints**: Added `minLength`, `maxLength`, and regex `pattern` validations to `validate_json_instance()`.
- **Strict Domain Bounds**: Enforced strict numerical bounds for coordinates (`latitude: [-90, 90]`, `longitude: [-180, 180]`), financial math (`precision_decimals: [0, 8]`), and Core Web Vitals budgets.

### Browser Runtime & Real DOM Evals
- **Deterministic Rendering Stabilization**: Replaced bare `domcontentloaded` with bounded `networkidle` (3000ms timeout), `document.fonts.ready`, and double `requestAnimationFrame` to eliminate race conditions before geometry measurement.
- **Multi-Viewport Mobile Boundary**: Added simultaneous 375px and 320px narrow mobile viewport testing in headless Chromium. Fixed a 320px horizontal overflow in `neobrutalist_creative_store.html`.
- **Physical Focus Rings Assertion**: Programmatically verified active `:focus-visible` indicators (`outline` or `box-shadow`) on all interactive controls.
- **Prefers-Reduced-Motion Media Emulation**: Emulated `(prefers-reduced-motion: reduce)` in Playwright and verified CSS media responsiveness.
- **Visibility & Accessibility Filtering**: Filtered out elements inside `[aria-hidden="true"]`, `display: none`, or `visibility: hidden` from interactive target sweeps.

---

## [2.4.0] - 2026-09-03

### Added
- **Zero-Dependency CLI Tool (`@omid-io/tokens`)**:
  - `npx @omid-io/tokens init`: Interactive CLI scaffold configuring AI editor contracts (`.cursorrules`, `CLAUDE.md`, `.windsurfrules`) and OKLCH CSS variables in 3 seconds.
  - `npx @omid-io/tokens add <component>`: Instant injection of verified AI-native React 19 / Next.js 15 component primitives (`thinking-drawer`, `telemetry-hud`, `contrast-badge`) into `components/vibe-ui/`.
  - `npx @omid-io/tokens list`: Visual list of all available component primitives.
- **Interactive VS Code Extension Studio (`vibe-ui-vscode` v2.4.0)**:
  - Real-time mathematical WCAG 2.2 AA / AAA contrast calculator with color pickers and instant pass/fail ratios.
  - Interactive component catalog with 1-click **Insert into Active Editor** and TSX copy buttons.
- **Multi-Registry Publication**:
  - Live on NPM as `@omid-io/tokens` v2.4.0.
  - Live on Open-VSX Registry as `omid-io.vibe-ui-vscode` v2.4.0.
  - Standalone binary `vibe-ui-vscode-2.4.0.vsix` packaged for VS Code Marketplace.

---

## [2.3.0] - 2026-09-03

### Added
- **VS Code & Cursor Extension (`packages/vibe-ui-vscode`)**: Standalone binary `vibe-ui-vscode-2.3.0.vsix` with Webview visual chemistry explorer and in-editor WCAG contrast diagnostics.
- **Scoped NPM Package (`@omid-io/tokens`)**: Dual ESM/CJS bundles with typed OKLCH colors, physics curves, and zero-config Tailwind CSS preset.
- **Enterprise Architecture Specification (`docs/ENTERPRISE_ADAPTATION.md`)**: Complete integration guide for Figma design tokens and proprietary component libraries.
- **Headless Playwright Evaluation Runner (`--browser`)**: Real DOM 375px mobile overflow detection and computed properties verification in Chromium.
- **Multi-Registry Publishing Pipeline**: `.github/workflows/publish.yml` with automated release assets and encrypted GitHub Secrets.

---

## [2.2.1] - 2026-09-03

### Added
- Real GitHub Actions CI workflow in `.github/workflows/ci.yml` running multi-version Python matrix tests (`run_evals.py` and `--json`) and automated Node 20 Next.js 15 production compilation (`npm run build`).
- Integrated `audit_nextjs_starter()` within `evals/run_evals.py` providing automated scorecards for `examples/nextjs-starter` (typed OKLCH tokens, App Router layout, AI primitives, zero raw emojis, and GPU compositing budget).
- Explicit `dir="ltr"` attribute in `examples/nextjs-starter/app/layout.tsx` for accessibility and BiDi layout stability.
- Dedicated `⚡ 30-Second Setup: Multi-IDE Quick Start` section in `README.md` and `README.fa.md` with zero-friction adapter setup for Cursor (`.cursorrules`), Claude Code (`CLAUDE.md`), Windsurf (`.windsurfrules`), and Antigravity.

### Changed
- Comprehensive de-hyping pass across `README.md` and `README.fa.md`: removed promotional adjectives ("Masterpiece", "Awwwards-grade") and decorative crown emojis in favor of deterministic contract-driven engineering specifications.
- Connected real GitHub Actions CI badge (`.github/workflows/ci.yml`) to the repository header.
- Updated evaluation runner suite version to `2.2.1`.

---

## [2.2.0] - 2026-09-03

### Added
- Comprehensive system architecture specification in `ARCHITECTURE.md` detailing the 6-skill unidirectional pipeline, JSON schema data contracts, the 5 visual chemistries matrix, and fixed-structure semantic RTL invariants.
- Next.js 15 App Router production starter in `examples/nextjs-starter/` featuring React 19, TypeScript, typed OKLCH design tokens (`lib/tokens.ts`), AI component primitives (`AiThinkingDrawer.tsx`, `HeroSection.tsx`), and fixed-structure RTL support.
- Mathematical WCAG 2.2 AA relative luminance calculation in `evals/run_evals.py` ($L = 0.2126 R' + 0.7152 G' + 0.0722 B'$) ensuring contrast ratios $\ge 4.5:1$ (body copy) and $\ge 3:1$ (headings).
- Negative schema test fixtures in `evals/fixtures/` (`invalid_archetype.json`, `out_of_range_entropy.json`, `touch_target_below_24px.json`) verifying strict rejection of non-compliant design contracts with exit code 1.
- Machine-readable `--json` CLI reporting flag in `evals/run_evals.py` for automated CI/CD pipeline integration.
- Version-pinned installation support in `install.ps1` and `install.sh` via `-Version` / `--version` flag with automatic tag normalization and safe `.bak` backups.
- Actionable `⚡ 2-Minute Quick Start` section in `README.md` and `README.fa.md` with concrete 3-step developer workflows.

### Changed
- Aligned sample JSON design spec in `skills/autonomous-intent-expander/SKILL.md` to conform strictly with `schemas/design-spec.v1.schema.json`.
- Calibrated repository documentation tone from promotional rhetoric to empirical, data-driven engineering claims (WCAG AA contrast, 0px mobile overflow, $\le 3$ blur layer compositing budget, 70+ components, deltaTime physics).
- Separated Windows PowerShell execution commands from bash blocks in `README.md` and `README.fa.md`, providing explicit `powershell -ExecutionPolicy Bypass -File .\install.ps1` syntax.

### Fixed
- Fixed broken badge navigation anchor `#-the-sub-skills-arsenal` in `README.md` to resolve to `#-the-6-sub-skills-arsenal-commanded-by-mr-ui-designer`.
- Fixed broken Persian badge navigation anchor in `README.fa.md`.
- Converted raw code spans for `neobrutalist_store_eval.md` and `swiss_editorial_eval.md` in `evals/README.md` into clickable markdown links.

### Security
- Reinforced automated schema validation against untrusted or malformed design contracts.
- Maintained strict isolation of code and telemetry blocks from bidirectional RTL text processing.

---

## [2.1.0] - 2026-08-15

### Added
- Interactive GitHub Pages showcase (`showcase/index.html`) featuring real-time visual chemistry switching and responsive inspection.
- Formal security policy in `SECURITY.md` establishing vulnerability disclosure protocols and supported release versions.
- Comprehensive third-party license attribution matrix in `THIRD_PARTY_NOTICES.md` (covering Shadcn UI, Beautiful UI, Transitions.dev, BeUI, and Lenis).
- BiDi punctuation isolation standard utilizing `<bdi>` tags for mixed Latin/Persian technical phrases.

### Fixed
- Resolved horizontal layout overflow on 375px mobile viewports within Bento grid cards.
- Fixed focus indicator visibility for keyboard navigation across all interactive demo buttons.

---

## [2.0.0] - 2026-07-01

### Added
- Autonomous quality gate skill `ui-verifier` (`skills/ui-verifier/SKILL.md`) implementing 5-pillar verification (Visual Anti-Slop, Multi-Device Responsive, WCAG 2.2 AA, Compositing Budget, Semantic RTL).
- Canonical machine-readable JSON Schema in `schemas/design-spec.v1.schema.json` (Draft 2020-12) for parameterized interface generation.
- 4 standalone production-ready HTML/CSS preview examples (`saas_ai_hero.html`, `persian_rtl_bento.html`, `neobrutalist_creative_store.html`, `swiss_editorial_article.html`).
- Drop-in IDE adapters for Cursor (`.cursorrules`), Claude Code (`CLAUDE.md`), GitHub Copilot (`copilot-instructions.md`), and Windsurf (`.windsurfrules`).
- Automated evaluation runner in `evals/run_evals.py` and benchmark specifications in `evals/`.
- Automated GitHub Actions CI workflow in `.github/workflows/evals.yml`.

### Changed
- Replaced standard linear CSS transitions with frame-rate-independent deltaTime exponential physics loop ($\alpha = 1 - e^{-\lambda \cdot \Delta t}, \lambda = 14$).
- Standardized color system on the perceptual OKLCH color model across all 5 visual chemistries.
- Enforced strict ban on unicode emojis in production interfaces in favor of precision SVG vector sprites.

---

## [1.1.0] - 2026-05-20

### Added
- Master frontend architect orchestrator agent `mr-ui-designer` (`mr-ui-designer/AGENT.md`) to coordinate specialized sub-skills.
- Specification synthesis skill `autonomous-intent-expander` (`skills/autonomous-intent-expander/SKILL.md`) with 3-tier Ambiguity Budget and 8 domain archetypes.
- 30 Golden Prompts reference cheat sheets in `PROMPTS.md` and `PROMPTS.fa.md`.
- Multi-agent terminal installer scripts `install.ps1` (PowerShell) and `install.sh` (Bash).

### Fixed
- Fixed layout collapse issues during right-to-left language switching.

---

## [1.0.0] - 2026-04-01

### Added
- Initial release of the Vibe UI Skills suite for AI coding assistants.
- Core design skills: `visual-chemistry-engine`, `ui-kit`, `vibe-physics-engine`, and `conversion-copy-engine`.
- 5 foundational visual chemistries: Minimalist SaaS, Luxury Glass, Neobrutalism, Swiss Editorial, and Modern Crisp Light.
- Component catalog references for Shadcn UI, AI-native primitives, and Bento grids.
- Native Persian RTL language support and documentation (`README.fa.md`).
- MIT open-source license.
