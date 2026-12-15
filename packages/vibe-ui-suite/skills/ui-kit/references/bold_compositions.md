# Safe-Bold Composition Primitives (`bold_compositions.md`)

> Universal, overflow-free (`0px` horizontal overflow at `390px`, `768px`, `1440px`), accessible layout primitives for ALL domains (LTR and native Persian RTL).

---

## 1. Safe Geometry Locks (Include in Base Stylesheet)

```css
html, body {
  overflow-x: clip; /* Never overflow-x: hidden, which breaks position: sticky */
}

*, *::before, *::after {
  box-sizing: border-box;
  min-width: 0;
}

img, video, svg {
  max-width: 100%;
  height: auto;
}
```

- **No fixed pixel widths `> 430px`** on containers or media stages.
- **Logical properties only** (`margin-inline`, `padding-inline`, `inset-inline-start`, `inset-inline-end`) so LTR and `<html lang="fa" dir="rtl">` mirror naturally. Isolate numbers, `@handles`, URLs, and code with `<bdi dir="ltr">...</bdi>`.

---

## 2. CSS Breakout Grid (`data-composition="full-bleed"`)

Never use `width: 100vw` + negative margins (which overflows when scrollbars are visible). Use a named-line CSS Grid:

```css
.vibe-page {
  display: grid;
  grid-template-columns:
    [full-start] minmax(var(--page-gutter, 1.25rem), 1fr)
    [content-start] min(100% - 2 * var(--page-gutter, 1.25rem), 1240px)
    [content-end] minmax(var(--page-gutter, 1.25rem), 1fr)
    [full-end];
}

.vibe-page > * { grid-column: content; }
.vibe-page > .vibe-full-bleed { grid-column: full; overflow-x: clip; }
```

- Hero media inside `.vibe-full-bleed` MUST use `loading="eager" fetchpriority="high"` and a calibrated contrast scrim underneath overlaid text (`>= 4.5:1`).

---

## 3. Editorial Index List (`data-composition="editorial-index-list"`)

Replaces repetitive bordered white card grids for service catalogs, feature lists, menus, or project archives:

```css
.vibe-editorial-index {
  border-top: 1px solid var(--border-hairline);
}

.vibe-editorial-row {
  display: grid;
  grid-template-columns: 3.5rem minmax(0, 1fr) auto;
  gap: 1rem 1.5rem;
  align-items: baseline;
  padding-block: 1.35rem;
  border-bottom: 1px solid var(--border-hairline);
  transition: border-color 220ms cubic-bezier(0.16, 1, 0.3, 1);
}

@media (max-width: 767px) {
  .vibe-editorial-row {
    grid-template-columns: 2.5rem minmax(0, 1fr);
  }
}

@media (hover: hover) and (pointer: fine) {
  .vibe-editorial-row:hover { border-bottom-color: var(--ink-primary); }
}
```

- Pair with a **single** sticky or floating preview stage on desktop (`>= 1024px`) that updates on hover/focus/click rather than duplicating cards for every row.

---

## 4. Fractional Asymmetric Split (`data-composition="asymmetric-split"`)

Never fake asymmetry with `position: absolute; left: 120%`. Use fractional grid tracks that collapse cleanly to 1 column on mobile:

```css
.vibe-asymmetric-split {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
  gap: clamp(1.5rem, 4vw, 4rem);
  align-items: start;
}

.vibe-sticky-narrative {
  position: sticky;
  top: 5.5rem;
}

@media (max-width: 900px) {
  .vibe-asymmetric-split { grid-template-columns: minmax(0, 1fr); }
  .vibe-sticky-narrative { position: static; }
}
```

---

## 5. Grid-Contained Overlap & Monumental Display Scale

- **Monumental Display:** `font-size: clamp(2.8rem, 8.5vw, 7.2rem); line-height: 0.96; text-wrap: balance;` (for Persian `Vazirmatn`, keep `letter-spacing: 0; font-style: normal;`).
- **Controlled Overlap:** Place overlapping media inside a `.media-stage { overflow: clip; }` grid cell using `margin-block-start: -3rem` on desktop (`>= 900px`) and reset `margin-block-start: 0` on mobile (`<= 899px`). Decorative layers MUST carry `aria-hidden="true"` and `pointer-events: none`.

---

## 6. Concierge Split Booking / Action Flow

For reservation, onboarding, or consultation sections, use a 2-column split (narrative + trust cues on start column; interactive chip/slot selector + live summary on end column) instead of a centered generic checkout box.

---

## 7. Trendy Layered Hero Archetype (Overlapping Media + Floating Tinted Glass)

Replace flat 2-column hero boxes with an atmospheric, layered stage:
- Ambient multi-stop radial/mesh gradient backdrop (`pointer-events: none; aria-hidden="true"`).
- Primary focal image frame + overlapping secondary detail frame (`border-radius: 1.5rem`, `box-shadow: 0 28px 60px -16px color-mix(in oklch, var(--brand-primary) 24%, transparent)`).
- Floating **tinted glass** credential/highlight pill (`backdrop-filter: blur(18px) saturate(140%)`) anchored over the lower corner of the hero stage (`margin-block-start: -3.5rem` on desktop, resetting cleanly on mobile).

---

## 8. Tinted Glassmorphism, Rich Gradients & Multi-Layer Shadows

```css
.vibe-tinted-glass {
  background: color-mix(in oklch, var(--surface-elevated, #ffffff) 72%, var(--brand-accent, #10b981) 8%);
  backdrop-filter: blur(18px) saturate(150%);
  -webkit-backdrop-filter: blur(18px) saturate(150%);
  border: 1px solid color-mix(in oklch, var(--ink-primary) 10%, rgba(255, 255, 255, 0.45));
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.55),
    0 20px 48px -14px color-mix(in oklch, var(--brand-primary) 20%, transparent),
    0 4px 14px -4px rgba(15, 23, 42, 0.08);
}

.vibe-luxe-card {
  position: relative;
  overflow: hidden;
  border-radius: 1.35rem;
  transition:
    transform 360ms cubic-bezier(0.16, 1, 0.3, 1),
    box-shadow 360ms cubic-bezier(0.16, 1, 0.3, 1),
    border-color 280ms ease;
}

.vibe-luxe-card:hover {
  transform: translateY(-6px);
  box-shadow:
    0 28px 56px -14px color-mix(in oklch, var(--brand-primary) 26%, transparent),
    0 10px 24px -8px rgba(15, 23, 42, 0.12);
}

.vibe-luxe-card img {
  transition: transform 640ms cubic-bezier(0.16, 1, 0.3, 1);
}

.vibe-luxe-card:hover img {
  transform: scale(1.06);
}
```

---

## 9. Universal Entrance, Scroll Choreography & Tactile Hover

Every section, heading, media frame, and interactive card MUST participate in entrance/scroll reveal (`[data-reveal]`):

```css
[data-reveal] {
  opacity: 0;
  transform: translateY(26px) scale(0.985);
  transition:
    opacity 700ms cubic-bezier(0.16, 1, 0.3, 1),
    transform 700ms cubic-bezier(0.16, 1, 0.3, 1);
  transition-delay: calc(var(--stagger, 0) * 70ms);
}

[data-reveal].is-visible {
  opacity: 1;
  transform: none;
}

@media (prefers-reduced-motion: reduce) {
  [data-reveal] {
    opacity: 1;
    transform: none;
    transition: none;
  }
  .vibe-luxe-card:hover,
  .vibe-luxe-card:hover img {
    transform: none;
  }
}
```
