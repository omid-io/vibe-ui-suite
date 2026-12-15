<div align="center">

<img src="assets/icon.png" alt="Vibe UI Suite Logo" width="96" height="96" style="border-radius: 18px; margin-bottom: 12px;">

# Vibe UI Suite

**Contract-driven frontend engineering, design-system constraints, and runtime verification for AI coding assistants.**

[![CI Pipeline](https://github.com/omid-io/vibe-ui-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/omid-io/vibe-ui-suite/actions/workflows/ci.yml)
[![npm version](https://img.shields.io/npm/v/vibe-ui-suite.svg?color=cb3837&label=npm)](https://www.npmjs.com/package/vibe-ui-suite)
[![npm downloads](https://img.shields.io/npm/dm/vibe-ui-suite?color=red&label=npm%20downloads)](https://www.npmjs.com/package/vibe-ui-suite)
[![Open-VSX Downloads](https://img.shields.io/open-vsx/dt/omid-io/vibe-ui-vscode?color=green&logo=eclipseche&label=open-vsx%20downloads)](https://open-vsx.org/extension/omid-io/vibe-ui-vscode)
[![VS Code Marketplace Installs](https://img.shields.io/visual-studio-marketplace/i/omid-io.vibe-ui-vscode?color=blue&logo=visual-studio-code&label=marketplace%20installs)](https://marketplace.visualstudio.com/items?itemName=omid-io.vibe-ui-vscode)
[![GitHub Stars](https://img.shields.io/github/stars/omid-io/vibe-ui-suite?style=social)](https://github.com/omid-io/vibe-ui-suite)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![WCAG 2.2 AA](https://img.shields.io/badge/WCAG_2.2-AA_Mathematical-success.svg)](evals/)

<p align="center">
  <a href="README.fa.md"><strong>فارسی (Persian Documentation)</strong></a> •
  <a href="ARCHITECTURE.md"><strong>Architecture Specification</strong></a> •
  <a href="docs/ENTERPRISE_ADAPTATION.md"><strong>Enterprise Guide</strong></a> •
  <a href="https://omid-io.github.io/vibe-ui-suite/"><strong>Interactive Studio Playground</strong></a>
</p>

</div>

---

## ⚖️ Visual Impact: Vanilla AI Slop vs. Vibe UI Masterpiece

What happens when you ask a standard AI assistant to generate a frontend component?

```text
┌──────────────────────────────────────┐  vs  ┌──────────────────────────────────────┐
│ ❌ VANILLA AI SLOP                   │      │ ✨ VIBE UI MASTERPIECE               │
├──────────────────────────────────────┤      ├──────────────────────────────────────┤
│ • Generic purple gradient buttons    │      │ • Strict Light-First Canvas & Depth  │
│ • Low contrast text (3.2:1 FAILS AA) │      │ • Mathematical WCAG 2.2 AAA (18.8:1) │
│ • Lazy dark-canvas bias              │      │ • Contextual Ambient Hero Loops      │
│ • Hallucinated raw emojis            │      │ • Crisp Vector SVGs & Clean Icons    │
│ • Dead toggle cards & static mockups │      │ • Living React 19 TSX + Dual Theme   │
│ • Rushed, flat, uninspired output    │      │ • Trend-First Harvest (Dribbble/etc) │
│ • Empty blank or broken image links  │      │ • Curated 24-Domain Unsplash CDN     │
│ • Broken mobile overflow (390px)     │      │ • Harness-Native Multi-Viewport Evidence│
│ • Mixed direction text / numbers     │      │ • On-Demand Scoped RTL & BiDi Guard  │
└──────────────────────────────────────┘      └──────────────────────────────────────┘
```

👉 **[Launch the Interactive Design Compiler Studio Live](https://omid-io.github.io/vibe-ui-suite/)** — Zero server latency, instantaneous client-side domain inference & component preview.

---

Vibe UI Suite gives AI coding assistants (Cursor, Claude Code, Windsurf, Antigravity) a structured, machine-checkable framework to plan, implement, and verify frontend interfaces.

Instead of relying on fragile prompt engineering ("make this dashboard look clean and modern"), Vibe UI establishes an explicit compiler-style pipeline:

```text
User Intent
    ↓
Intent Expansion (Structured 6-Dimensional Contract • P01-P30 Specs)
    ↓
Machine-Readable Schema (design-spec.v1.schema.json)
    ↓
Macro Archetype Selection (7 Visual Archetypes Vault)
    ↓
Code Implementation (Next.js 15 / React 19 TSX / Tailwind OKLCH)
    ↓
Static Evaluation (Schema, luminance math, negative fixtures)
    ↓
Harness-Native Browser Evaluation (mobile / tablet / desktop evidence)
    ↓
Verified Output or Actionable Failure Diagnostics
```

> **Day-One Transparency**: Vibe UI Suite is built upon **The Two Golden Pillars: Trend Inspiration & Living Visual Feedback Loop** (featuring **Living Micro-Interactions, Galaxy Inspiration Standard, Section Blocks & MCP Server**). Anchored on Pillar 1 (offline, reproducible inspiration from local BM25 ranking over the versioned Design Genome and curated benchmark metadata; this module does not live-scrape GitHub stars or third-party trend sites) and Pillar 2 (harness-native browser verification across Mobile 390px, Tablet 768px and Desktop 1440px; the package never installs or controls a browser), Galaxy Inspiration Engine (3,800+ community elements with offline caching), Curated High-Res Unsplash Asset Vault covering all 24 canonical domains with tested HTTP 200 CDN URLs, clean component catalog with living interactive micro-interactions (`shimmer-button`, `cyber-loader`, `holographic-card`, `tactile-switch`, `glow-input`), full section blocks (`bento-hero`, `pricing-matrix`, `feature-grid`, `glass-navbar`, `conversion-cta`, `faq-accordion`), living React 19 TSX generation (`-f tsx`), zero-dependency TypeScript audit (`audit`), standard MCP server (`mcp`), and synchronized cross-platform tooling across npm, Python CLI, and VS Code. Constructive criticism, issues, and contributions from frontend engineers and AI researchers are warmly welcomed.

---

## 👑 Sovereign Multi-Agent Swarm Architecture

> **Eliminating the "Solo Shortcut":** Single AI models attempting to design, curate, code, and test simultaneously suffer from confirmation bias and hallucinated shortcuts.  
> Vibe UI introduces the **Sovereign Multi-Agent Swarm** led by `vibe-ui-agent` (`agents/vibe-ui-agent.md`): a 5-phase autonomous pipeline where a non-coding supervisor orchestrates specialized agents with zero human micromanagement and universal multi-harness portability.

```mermaid
flowchart TD
    User(["👤 User: 'Make my web UI look incredible'"]) --> Orchestrator["👑 vibe-ui-agent<br/>(Sovereign Orchestrator • Zero Code Writing)"]
    
    subgraph SwarmPipeline ["The 5-Phase Autonomous Swarm (agents/)"]
        Orchestrator --> P1["💡 Phase 1: vibe-concept-architect<br/>Expands 1-line lazy prompts into psychographics & layout archetypes"]
        P1 --> P2["🔍 Phase 2: vibe-trend-hunter<br/>Ranks curated GitHub benchmark metadata with local BM25 & searches offline Galaxy"]
        P2 --> P3["🎨 Phase 3: vibe-art-director<br/>Synthesizes OKLCH color tokens, typography & Design Blueprint"]
        P3 --> P4["🛠️ Phase 4: vibe-master-builder<br/>Single-author HTML / React 19 TSX synthesis with spring physics"]
        P4 --> P5["📸 Active Harness Browser<br/>Captures Mobile (390px), Tablet (768px) & Desktop (1440px) evidence"]
        P5 --> P6["👁️ Phase 5: vibe-visual-auditor & 🛡️ vibe-tech-auditor<br/>Adversarial Inspection: WCAG AA, 0px overflow, visual harmony"]
    end
    
    P6 -- "Defects Detected (Max 3 Loops)" --> PunchList["Atomic 3-Item Punch List"]
    PunchList --> P4
    P6 -- "PASS" --> Delivery(["✨ Verified Production Artifact + Dual-Viewport Screenshots"])
```

### ⚡ Dual-Mode Quickstart: Local Prototype Engine vs. Full LLM Agent Swarm
- **Full Custom Designs & Production Apps:** Invoke **`@vibe-ui-agent`** inside Antigravity, Cursor, or Claude Code to run the **6-Agent LLM Sovereign Swarm** (`vibe-concept-architect` -> `vibe-trend-hunter` -> `vibe-art-director` -> `vibe-master-builder` -> `vibe-tech-auditor` & `vibe-visual-auditor`).
- **Quick Static Prototypes & CI Smoke Tests (Deterministic Local Prototype Engine):**

```bash
# Direct execution via npx (Local Prototype Engine — deterministic Python generator, no LLM subagents)
npx vibe-ui-suite swarm "Modern Dark Luxury Real Estate Showcase"

# Or via Python CLI
python vibe_cli.py swarm "High-velocity AI developer platform" -o landing.html
```

### 🏛️ The Specialized Swarm Roles (`agents/`)
Every agent is defined as an independent, portable specification in `agents/` ready to drop into any AI IDE:
- **`vibe-ui-agent`**: Sovereign Swarm Orchestrator. Coordinates execution state, enforces phase progression, and strictly obeys the **Zero Direct Code Writing Invariant**.
- **`vibe-concept-architect`** (Phase 1): Solves lazy prompts by determining product domain, audience psychographics, and spatial layout archetypes.
- **`vibe-trend-hunter`** (Phase 2): Ranks locally curated GitHub benchmark metadata with BM25 and searches 3,800+ offline Galaxy components. Star labels are cached metadata, not live GitHub counts.
- **`vibe-art-director`** (Phase 3): Compiles the binding `Design Style Blueprint` with calibrated OKLCH palettes and typography scales.
- **`vibe-master-builder`** (Phase 4): The sole code author, producing pristine HTML / React 19 TSX with spring physics and zero seams.
- **`vibe-visual-auditor` & `vibe-tech-auditor`** (Phase 5): Dual adversarial inspectors enforcing WCAG AA contrast (>=4.5:1), 0px mobile overflow, and visual hierarchy.

### 🌐 Universal Multi-Harness Portability
Vibe UI ships with zero host-path dependencies across all major AI harnesses:
- **Antigravity**: Local project plugin at `.agents/plugins/vibe-ui/` with dynamic runtime `define_subagent` registration.
- **Claude Code**: Native subagent discovery from `.claude/agents/`.
- **Cursor & Windsurf**: Direct workspace orchestration from root `AGENTS.md`.
- **NPM Package**: Distributed with all agent specifications packaged under `agents/`.

---

### Workflow 1: Build from Scratch (1-Line Lazy Greenfield)
Just give your AI assistant (Cursor, Claude Code, Windsurf, Copilot, Antigravity) a single sentence describing what you need:

```text
@vibe-ui-agent build a modern, high-conversion landing page for my project.
```

**Optional Domain or Vibe Hints (Never Required):**
- `@vibe-ui-agent build an analytics billing dashboard with Apple Cupertino fluid style`
- `@vibe-ui-agent design a crypto staking interface with dark terminal HUD aesthetic`
- `@vibe-ui-agent create a patient booking screen for an aesthetic dental clinic`

**What `vibe-ui-agent` guarantees automatically (Lazy-Prompt Protocol & The 5 Gates):**
- **Mandatory Pre-Edit Visual Audit:** Uses the browser already exposed by the active harness to inspect the current UI before structural changes; no browser driver is installed or launched by the package.
- **Architectural Paradigm & Local Benchmark Anchoring:** Selects paradigms using the local Design Genome, domain blueprints, and curated open-source benchmark metadata. The repository's Trend Hunter does not scrape Dribbble, Mobbin, Figma Community, Awwwards, or live GitHub star counts.
- **Structural DOM & Spatial Rhythm Overhaul:** Re-architects real layout structures and 8pt spatial rhythm (Zero Cosmetic-Only Patch Invariant).
- **Living Component & Rich Media Synthesis:** Injects tactile Galaxy micro-interactions (shimmer buttons, tactile switches, cyber loaders), authentic photography, and contextual ambient hero loops for creative portfolios and landing pages.
- **Silent Table-Stakes (Internal Worker Delegation):** OKLCH color math, WCAG AAA contrast, inline SVGs, and `<bdi>` isolation are handled invisibly by internal workers and never clutter primary deliverables.

---

### Workflow 2: Structural Redesign & Anti-Slop Rescue (Overhaul Ugly Existing UI)
When an existing screen looks flat, amateur, or cluttered (unbalanced spacing, dead layouts, or lack of visual hierarchy):

```text
@vibe-ui-agent this UI feels cluttered and dated. Re-architect and modernize it using Vibe UI structural standards.
```

**The Agent's Autonomous Multi-Step Pipeline:**
1. Uses the active harness browser to inspect the current screen and record baseline visual/runtime evidence.
2. Dismantles the dead container structure and replaces it with a clean Bento Grid or modern minimal architecture.
3. Rewires all buttons, inputs, and state into living micro-interaction primitives without breaking existing business logic.
4. Captures post-implementation screenshots at 390px, 768px and 1440px, inspects them with a vision-capable reviewer, and validates a SHA-bound browser evidence report.
5. Delivers a report focused 100% on spatial and structural transformation, keeping low-level styling baselines in the background.

---

### Workflow 3: Zero-Touch Project Setup (Let the Agent Install Everything)
When starting a new project or onboarding Vibe UI Suite without touching the terminal:

```text
Install and configure vibe-ui-suite in this project and activate vibe-ui-agent rules.
```

**The agent autonomously:**
1. Runs `npm install vibe-ui-suite` in your project terminal.
2. Injects `@import "vibe-ui-suite/v4.css";` into your main stylesheet (`app/globals.css` or `src/index.css`).
3. Creates your editor rule file (`.cursorrules`, `CLAUDE.md`, or `AGENTS.md`) with the full `vibe-ui-agent` protocol.

---

### 🎨 The 8 Canonical Visual Archetypes (Autonomous or User-Specified)
You never need to choose a style—`vibe-ui-agent` automatically selects the ideal archetype based on your domain. However, you can explicitly request any archetype from the **Design Vault** (`data/design_vault/archetypes.json`):

| Macro Archetype | Visual Philosophy | Key Surface & Lighting Physics | Best Suited For |
| :--- | :--- | :--- | :--- |
| **`Linear Dev HUD`** | Obsidian dark canvases, micro-terminal telemetry, monospace metrics | Cyan/Emerald radiance, hairline specular borders, live K8s sparklines | Cloud infra, dev tools, observability, APM |
| **`Swiss Editorial`** | Asymmetric typographic hierarchy, high editorial elegance, calm negative space | Crisp monochrome contrast, subtle hairlines, serif/sans harmonic balance | Media publications, architecture, luxury studios |
| **`Cupertino Glass`** | Multi-layer frosted glass, organic squircle curves, fluid spring physics | Ambient depth, liquid glass surfaces, tactile responsive states | Consumer SaaS, health, mobile-first web apps |
| **`Full-Bleed Bento`** | Asymmetric 4-tile bento grid, variable visual weights, dynamic sparklines | Hairline specular top highlights, mousemove spotlight radiance | AI intelligence platforms, creative tools, enterprise |
| **`Quiet Luxury`** | Warm champagne/stone palettes, tactile serif accents, clinical precision | Interactive Before/After drag split sliders, certified badge seals | Aesthetic healthcare, dental clinics, bespoke commerce |
| **`Cyber Terminal`** | Retro-futuristic phosphor green/amber, scanline telemetry, high density | Monospace HUD matrices, live status indicators, zero fluff | Web3, security auditing, hardware interfaces |
| **`Centered Stage`** | Single focal product presentation, large bold typography, floating 3D stage | Radial mesh glow cone (`blur-[140px]`), atmospheric canvas vector grid | High-conversion landing pages, product debuts |
| **`Monochrome Laser Mint`** | Ultra-dark graphite canvases, laser mint & cyan telemetry, editorial serif headings | Hairline `#27272a` borders, `#00f5a0` telemetry, deep `#09090b` obsidian | High-frequency trading, Web3, developer security |

---

### Autonomous CLI Interface Generation (`vibe_cli.py`)
Generate complete, production-grade standalone web applications or React 19 components directly from your terminal:

```bash
# 1. Generate autonomous masterpiece HTML with interactive sliders & macOS chrome:
python vibe_cli.py generate "یک سایت کلینیک زیبایی با رزرو آنلاین و نمونه کارهای قبل و بعد" -o clinic.html

# 2. Generate living React 19 / TypeScript component (.tsx) with stateful hooks:
python vibe_cli.py generate "A modern developer observability dashboard with latency metrics" -f tsx -o DevDashboard.tsx

# 3. Verify any generated artifact against production audit gates:
python vibe_cli.py verify clinic.html

# 4. Run sub-second static inspection & token audit (2px drift, color drift, orphan hover):
python vibe_cli.py inspect clinic.html
```

---

### Alternative: 1-Command Interactive CLI Setup
If you prefer running a guided interactive wizard in your terminal:
```bash
npx vibe-ui-suite init
```

---

## 🎨 Native Tailwind CSS v4 (@theme) — Zero Config

In your `app/globals.css` or main stylesheet:
```css
@import "tailwindcss";
@import "vibe-ui-suite/v4.css";
```
Zero JavaScript configuration files needed. Instantly unlocks:
- **Semantic OKLCH colors**: `bg-vibe-canvas`, `bg-vibe-surface`, `text-vibe-primary`, `border-vibe-border`
- **Physics curves**: `ease-vibe-spring`, `ease-vibe-snap`, `ease-vibe-glide` (or utility `.vibe-spring`)
- **Material shadows**: `shadow-vibe-brutal`, `shadow-vibe-glass`

---

## 📦 Verified Component Recipes (`add`)

Add production-ready, accessible component templates directly into `components/vibe-ui/`:
```bash
# Core AI & Telemetry Primitives:
npx vibe-ui-suite add thinking-drawer
npx vibe-ui-suite add telemetry-hud
npx vibe-ui-suite add contrast-badge
npx vibe-ui-suite add theme-toggle

# Full Section Blocks:
npx vibe-ui-suite add bento-hero
npx vibe-ui-suite add pricing-matrix
npx vibe-ui-suite add feature-grid
npx vibe-ui-suite add glass-navbar
npx vibe-ui-suite add conversion-cta
npx vibe-ui-suite add faq-accordion

# Living Micro-Interactions:
npx vibe-ui-suite add shimmer-button
npx vibe-ui-suite add cyber-loader
npx vibe-ui-suite add holographic-card
npx vibe-ui-suite add tactile-switch
npx vibe-ui-suite add glow-input

# Pure TypeScript Zero-Python Audit:
npx vibe-ui-suite audit src/App.tsx

# Run Model Context Protocol (MCP) Server:
npx vibe-ui-suite mcp
```
List all available registry components:
```bash
npx vibe-ui-suite list
```

---

## 🌌 Galaxy Inspiration Engine (`inspire`)

Tap into a curated knowledge graph of over 3,800+ micro-interactions and component patterns directly from your terminal or AI agent (with auto-provisioned sub-10ms offline cache):
```bash
# Query community components with sub-10ms offline cache:
python vibe_cli.py inspire "neon cyber button"
python vibe_cli.py inspire "holographic card" -l 3

# Or via npm CLI:
npx vibe-ui-suite inspire "orbit loader"
```

---

## 💻 Editor Extensions (VS Code & Cursor)

Vibe UI is available directly inside your IDE sidebar:

- **VS Code Marketplace**: [`omid-io.vibe-ui-vscode`](https://marketplace.visualstudio.com/items?itemName=omid-io.vibe-ui-vscode)
- **Open-VSX Registry**: [`omid-io.vibe-ui-vscode`](https://open-vsx.org/extension/omid-io/vibe-ui-vscode) (for Cursor, Windsurf, VSCodium)

### Features:
- **Interactive WCAG 2.2 Contrast Calculator**: Real-time color pickers with instant relative luminance calculation ($L_1 / L_2$) and dynamic Pass/Fail badges.
- **1-Click Component Inserter**: Insert component templates directly into your active text editor.
- **In-Editor Audit Command**: `Ctrl+Shift+P` ➔ `Vibe UI: Audit Active File Contrast`.

---

## 🏛️ Architecture: The 6-Skill Orchestration DAG

The system is coordinated by a lead architect agent (**`vibe-ui-agent`**) that orchestrates 6 specialized sub-skills:

```text
               ┌──────────────────────────────┐
               │  User Prompt: "Build a UI"   │
               └──────────────┬───────────────┘
                              │
                              ▼
               ┌──────────────────────────────┐
               │        vibe-ui-agent         │
               │  (Lead Frontend Architect)   │
               └──────────────┬───────────────┘
                              │
       ┌──────────────┬───────┴───────┬──────────────┐
       ▼              ▼               ▼              ▼
┌──────────────┐┌──────────────┐┌──────────────┐┌──────────────┐
│  autonomous- ││   visual-    ││   ui-kit     ││    vibe-     │
│    intent-   ││  chemistry-  ││ (18 Templates││   physics-   │
│   expander   ││    engine    ││  + 50+ Specs)││    engine    │
└──────┬───────┘└──────┬───────┘└──────┬───────┘└──────┬───────┘
       │               │               │               │
       └───────────────┼───────────────┴───────────────┘
                       │
                       ▼
       ┌──────────────────────────────┐
       │   conversion-copy-engine     │
       │   (PAS, JTBD, Anti-Deception)│
       └──────────────┬───────────────┘
                      │
                      ▼
       ┌──────────────────────────────┐
       │         ui-verifier          │
       │  (5-Pillar Quality Gate)     │
       └──────────────┬───────────────┘
                      │
                      ▼
       ┌──────────────────────────────┐
       │ Evaluated Frontend Code + Log│
       └──────────────────────────────┘
```

| Sub-Skill | Role & Boundary | Primary Constraint |
| :--- | :--- | :--- |
| **`autonomous-intent-expander`** | Intent synthesis via structured 6-dimensional contract | Calibrated Ambiguity Budget; rejects unstated business assumptions |
| **`visual-chemistry-engine`** | Cohesive aesthetic system selection | 5 distinct chemistries; anti-repetition constraint across projects |
| **`ui-kit`** | Component primitives & interaction patterns | AI reasoning drawers, tool chips, telemetry HUDs, Bento recipes |
| **`vibe-physics-engine`** | Motion, color, and GPU budgets | OKLCH perceptual spaces, spring curves, strict $\le 3$ blur layer limit |
| **`conversion-copy-engine`** | Strategic narrative architecture | Domain-aware copy; strictly prohibits fake testimonials or false urgency |
| **`ui-verifier`** | Automated quality & accessibility gates | Static checks + validated harness-owned browser evidence |

---

## 🎨 The Eight Canonical Visual Chemistries

Vibe UI defines eight visual systems for consistent design decisions:

1. **Minimalist SaaS**: Monochrome restraint, precision borders, high information density, Geist/Inter functional typography (`oklch(0.12 0.01 260)`).
2. **Luxury Glassmorphism 2.0**: Dark substrates, specular Fresnel highlights, subtle gold accents, up to 8 controlled GPU backdrop blur layers (`oklch(0.08 0.02 270)`).
3. **Neobrutalism**: High-contrast saturated cards, hard 3-4px black offset geometric drop-shadows, zero blur, explicit physical boundaries (`oklch(0.98 0.02 95)`).
4. **Swiss Editorial**: Asymmetric typographic grid, generous negative space, International Typographic Style with serif/sans harmony (`oklch(0.97 0.005 80)`).
5. **Stripe Crisp Light**: Developer-first documentation aesthetic, micro-borders, clean typography, subtle shadows (`oklch(0.99 0.002 250)`).
6. **Apple Cupertino Fluid**: Continuous corner curvature (`squircle`), tactile spring physics, translucent materials, dynamic responsive states.
7. **Cinematic Motion & Depth**: Nocturnal void (`#050508`), ambient looping media from `cinematic_media_shelf.json`, high-contrast text scrims.
8. **Monochrome Graphite & Laser Mint**: Deep obsidian/graphite (`#09090b`), laser mint (`#00f5a0`) / cyan (`#22d3ee`) telemetry, geometric sans paired with editorial italic serifs.

---

## ⚡ The Lightswind Kinetic Living Standard

Production web experiences must feel tactile, responsive, and alive. Vibe UI codifies 6 mandatory kinetic living principles:

1. **Kinetic Arrow Cursor & Trailing Physics**:
   - Total suppression of the default OS cursor (`cursor: none !important`).
   - Ultra-responsive, zero-lag glowing focal dot (`#vibeCursorDot`) tracking mouse coordinates 1:1.
   - Angled SVG chevron follower (`#vibeCursorFollower`) with spring inertia and velocity rotation physics (`Math.atan2`).
2. **Spotlight Dot-Matrix Mesh**:
   - Subtle dot-matrix substrate revealed through an interactive radial gradient spotlight cone (`radial-gradient(circle at X Y, ...)`).
3. **Infinite Marquee Velocity Rails**:
   - Hardware-accelerated ticker ribbons utilizing `translate3d(0, 0, 0)` to `translate3d(-50%, 0, 0)` with pause-on-hover and zero scroll-reveal transform collision.
4. **Curated Editorial Photography (`AssetDirector`)**:
   - Automatic injection of high-resolution, thematic Unsplash editorial imagery with verified domain relevance and graceful SVG fallbacks.
5. **Cinematic Stagger Scroll-Reveals**:
   - Progressive `IntersectionObserver` triggers animating elements into view with simultaneous opacity, Y-axis translation, and blur removal.
6. **Progressive Lazy Image Blur-Up**:
   - High-craft image loading transition shifting from `filter: blur(12px)` to crisp native rendering on load.

---

## 🌐 Fixed-Structure Semantic RTL

Standard AI-generated interfaces frequently fail on Right-to-Left (RTL) languages by naively flipping the entire DOM tree with `dir="rtl"`, inverting navigation columns, telemetry charts, and numeric sequences.

Vibe UI enforces **Fixed-Structure Semantic RTL**:
- **Physical Macro Stability**: Application layout coordinates (sidebars, toolbars, chart axes) remain physically stable.
- **Content-Level RTL**: RTL is applied strictly to typography, paragraphs, and reading flows using CSS logical properties (`margin-inline-start`, `text-align: start`).
- **BiDi Resilience**: Technical identifiers, code blocks, URLs, and telemetry HUDs are explicitly isolated with `<bdi>` or `dir="ltr"`.

---

## 🧪 Evaluation Suite & Runtime Quality Gates

Rendered browser verification is owned by the active AI harness, not bundled into Vibe UI. See the [Harness-Native Browser Evidence Contract](docs/HARNESS_BROWSER_EVIDENCE.md) for the request/report protocol and SHA-256 acceptance rules.

The repository includes an automated test runner:

 ```bash
# 1. Run deterministic static checks & negative fixtures
python evals/run_evals.py

# 2. Run machine-readable CI output
python evals/run_evals.py --json

# 3. Run the swarm; it emits a browser request and stays unaccepted until the active harness supplies matching evidence.
npx vibe-ui-suite swarm "Build a polished product interface" --output swarm_output.html --json

# 4. Validate the final browser report against the exact artifact
npx vibe-ui-suite browser-evidence validate .vibe/browser-evidence.json --artifact swarm_output.html
```

### Deterministic vs. Heuristic Checks:

| Verification Gate | Type | Method | Scope |
| :--- | :--- | :--- | :--- |
| **JSON Schema Validation** | Deterministic | Draft 2020-12 Schema Validator | Validates technical design spec with `additionalProperties: false` |
| **Negative Fixture Rejection** | Deterministic | Exit code assertion | Verifies exit code 1 on out-of-range entropy, invalid archetypes, or touch targets $< 24\text{px}$ |
| **Relative Luminance & Contrast** | Deterministic | $L = 0.2126 R' + 0.7152 G' + 0.0722 B'$ | Enforces WCAG AA ($\ge 4.5:1$ body, $\ge 3.0:1$ headings) |
| **Mobile Viewport Overflow** | Runtime | Harness browser measurement (`scrollWidth <= clientWidth`) | Verifies 0px horizontal overflow across 375px and 390px viewports |
| **Semantic Clickables** | Static / Lint | Regex DOM tree audit | Asserts 0 raw `<div onclick>` instances (buttons/anchors required) |
| **Focus Rings** | Static / Lint | CSS rule check | Verifies presence of `:focus-visible` styles |
| **GPU Compositing Budget** | Static / Heuristic | CSS rule check | Enforces $\le 3$ active `backdrop-filter` blur layers |

---

## 📦 Next.js 15 Production Starter

A reference production starter is available under [`examples/nextjs-starter/`](examples/nextjs-starter/):
- **Core**: Next.js 15 App Router, React 19, TypeScript 5, Tailwind CSS.
- **Typed OKLCH Tokens**: [`lib/tokens.ts`](examples/nextjs-starter/lib/tokens.ts) exporting all 5 chemistries.
- **AI Primitives**: [`AiThinkingDrawer.tsx`](examples/nextjs-starter/components/AiThinkingDrawer.tsx) with zero-JS CSS Grid height transitions and accessible ARIA live regions.
- **Verified Clean Build**: Compiles in production mode (`npm run build`) in CI with zero type errors.

---

## 🛡️ What Vibe UI Is — and What It Is Not

### What It Is:
- A contract-driven linter, design system, and verification layer for AI coding assistants.
- An orchestration DAG that separates intent, visual rules, component code, copy, and verification.
- A set of executable evaluation gates that reject measurable UI regressions with non-zero exit codes.

### What It Is Not:
- It is **not** a guarantee that an AI-generated interface is 100% bug-free or production-ready without human review.
- It is **not** a replacement for comprehensive manual accessibility testing (screen readers, voice control).
- It is **not** an enterprise design system replacement; it is designed to bind into your existing `@company/ui` library via [`docs/ENTERPRISE_ADAPTATION.md`](docs/ENTERPRISE_ADAPTATION.md).

---

## 🤝 Contributing & Community

Vibe UI Suite is open-source under the **MIT License**. We actively welcome community contributions:
- New evaluation fixtures & negative tests
- Framework adapters (Vue, Svelte, Angular)
- Component recipes for the registry
- Real-world bug reports with minimal reproductions

```bash
git clone https://github.com/omid-io/vibe-ui-suite.git
cd vibe-ui-suite
python evals/run_evals.py
```

Maintainer: [Omid Zaferi](https://github.com/omid-io) • Issues: [GitHub Issues](https://github.com/omid-io/vibe-ui-suite/issues)
