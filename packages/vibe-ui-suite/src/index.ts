/**
 * @vibe-ui/tokens
 * Typed OKLCH design tokens, physics curves, and contrast utilities.
 */

export type VisualChemistryId =
  | 'MINIMALIST_SAAS'
  | 'LUXURY_GLASS_2'
  | 'NEOBRUTALISM'
  | 'SWISS_EDITORIAL'
  | 'STRIPE_CRISP_LIGHT'
  | 'APPLE_CUPERTINO'
  | 'CLAYMORPHISM'
  | 'CINEMATIC_MOTION';

export interface ChemistryColors {
  canvas: string;
  surface: string;
  border: string;
  primaryAccent: string;
  /** Text color on primary accent guaranteeing >= 4.5:1 (AA) or >= 7:1 (AAA) contrast */
  onPrimaryAccent: string;
  textPrimary: string;
  textMuted: string;
  ring: string;
}

export interface ChemistryTypography {
  display: string;
  body: string;
  mono: string;
}

export interface ChemistryPhysics {
  springStiffness: number;
  dampingRatio: number;
  lerpAlpha: string;
}

export interface VisualChemistry {
  id: VisualChemistryId;
  name: string;
  tagline: string;
  colors: ChemistryColors;
  darkColors?: ChemistryColors;
  typography: ChemistryTypography;
  physics: ChemistryPhysics;
}

export const VISUAL_CHEMISTRIES: Record<VisualChemistryId, VisualChemistry> = {
  MINIMALIST_SAAS: {
    id: 'MINIMALIST_SAAS',
    name: 'Minimalist SaaS',
    tagline: 'High-signal B2B productivity with subtle borders and monochrome restraint',
    colors: {
      canvas: 'oklch(0.985 0.002 264)',
      surface: 'oklch(1 0 0)',
      border: 'oklch(0.90 0.008 264)',
      primaryAccent: 'oklch(0.55 0.22 260)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.14 0.005 264)',
      textMuted: 'oklch(0.48 0.015 264)',
      ring: 'oklch(0.55 0.22 260)',
    },
    darkColors: {
      canvas: 'oklch(0.16 0.025 260)',
      surface: 'oklch(0.20 0.028 260)',
      border: 'oklch(0.30 0.025 260)',
      primaryAccent: 'oklch(0.65 0.22 260)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.98 0.002 260)',
      textMuted: 'oklch(0.70 0.015 260)',
      ring: 'oklch(0.65 0.22 260)',
    },
    typography: {
      display: 'Vazirmatn, Inter, system-ui, sans-serif',
      body: 'Vazirmatn, Inter, system-ui, sans-serif',
      mono: 'JetBrains Mono, Menlo, monospace',
    },
    physics: {
      springStiffness: 280,
      dampingRatio: 0.85,
      lerpAlpha: '1 - Math.exp(-14 * dt)',
    },
  },
  LUXURY_GLASS_2: {
    id: 'LUXURY_GLASS_2',
    name: 'Luxury Glassmorphism 2.0',
    tagline: 'Luminous light alabaster with specular Fresnel highlights and secondary OLED cockpit',
    colors: {
      canvas: 'oklch(0.985 0.006 85)',
      surface: 'oklch(1 0 0 / 0.88)',
      border: 'oklch(0.75 0.12 85 / 0.4)',
      primaryAccent: 'oklch(0.65 0.18 85)',
      onPrimaryAccent: 'oklch(0.12 0.02 85)',
      textPrimary: 'oklch(0.16 0.02 85)',
      textMuted: 'oklch(0.45 0.03 85)',
      ring: 'oklch(0.65 0.18 85)',
    },
    darkColors: {
      canvas: 'oklch(0.16 0.025 260)',
      surface: 'oklch(0.20 0.028 260 / 0.82)',
      border: 'oklch(0.75 0.15 85 / 0.35)',
      primaryAccent: 'oklch(0.78 0.16 85)',
      onPrimaryAccent: 'oklch(0.12 0.02 85)',
      textPrimary: 'oklch(0.98 0.005 85)',
      textMuted: 'oklch(0.72 0.03 85)',
      ring: 'oklch(0.78 0.16 85)',
    },
    typography: {
      display: 'Cinzel, Playfair Display, Vazirmatn, serif',
      body: 'Vazirmatn, Plus Jakarta Sans, sans-serif',
      mono: 'JetBrains Mono, monospace',
    },
    physics: {
      springStiffness: 180,
      dampingRatio: 0.92,
      lerpAlpha: '1 - Math.exp(-8 * dt)',
    },
  },
  NEOBRUTALISM: {
    id: 'NEOBRUTALISM',
    name: 'Neobrutalism',
    tagline: 'High-contrast saturated flat cards with hard 3px black offset shadows',
    colors: {
      canvas: 'oklch(0.96 0.01 95)',
      surface: 'oklch(0.99 0.002 95)',
      border: 'oklch(0.15 0.01 95)',
      primaryAccent: 'oklch(0.82 0.20 135)',
      onPrimaryAccent: 'oklch(0.10 0.01 95)',
      textPrimary: 'oklch(0.12 0.01 95)',
      textMuted: 'oklch(0.35 0.02 95)',
      ring: 'oklch(0.15 0.01 95)',
    },
    darkColors: {
      canvas: 'oklch(0.16 0.025 260)',
      surface: 'oklch(0.21 0.028 260)',
      border: 'oklch(0.95 0.01 95)',
      primaryAccent: 'oklch(0.82 0.20 135)',
      onPrimaryAccent: 'oklch(0.10 0.01 95)',
      textPrimary: 'oklch(0.96 0.01 95)',
      textMuted: 'oklch(0.72 0.02 260)',
      ring: 'oklch(0.82 0.20 135)',
    },
    typography: {
      display: 'Space Grotesk, Syne, Vazirmatn, sans-serif',
      body: 'Vazirmatn, Space Grotesk, sans-serif',
      mono: 'Space Mono, monospace',
    },
    physics: {
      springStiffness: 450,
      dampingRatio: 0.7,
      lerpAlpha: '1 - Math.exp(-22 * dt)',
    },
  },
  SWISS_EDITORIAL: {
    id: 'SWISS_EDITORIAL',
    name: 'Swiss Editorial',
    tagline: 'Asymmetric typography-first layout inspired by International Typographic Style',
    colors: {
      canvas: 'oklch(0.97 0.005 80)',
      surface: 'oklch(0.93 0.008 80)',
      border: 'oklch(0.20 0.005 80)',
      primaryAccent: 'oklch(0.58 0.24 28)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.15 0.005 80)',
      textMuted: 'oklch(0.42 0.01 80)',
      ring: 'oklch(0.58 0.24 28)',
    },
    darkColors: {
      canvas: 'oklch(0.16 0.025 260)',
      surface: 'oklch(0.20 0.028 260)',
      border: 'oklch(0.35 0.02 260)',
      primaryAccent: 'oklch(0.68 0.22 28)',
      onPrimaryAccent: 'oklch(0.12 0.005 80)',
      textPrimary: 'oklch(0.95 0.005 80)',
      textMuted: 'oklch(0.70 0.015 260)',
      ring: 'oklch(0.68 0.22 28)',
    },
    typography: {
      display: 'Helvetica Neue, Arial, Vazirmatn, sans-serif',
      body: 'Newsreader, Georgia, Vazirmatn, serif',
      mono: 'Courier New, monospace',
    },
    physics: {
      springStiffness: 300,
      dampingRatio: 0.9,
      lerpAlpha: '1 - Math.exp(-12 * dt)',
    },
  },
  STRIPE_CRISP_LIGHT: {
    id: 'STRIPE_CRISP_LIGHT',
    name: 'Stripe Crisp Light',
    tagline: 'Ultra-clean developer-first documentation layout with refined micro-borders',
    colors: {
      canvas: 'oklch(0.985 0.002 247.8)',
      surface: 'oklch(1 0 0)',
      border: 'oklch(0.90 0.008 247.8)',
      primaryAccent: 'oklch(0.55 0.22 265)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.20 0.02 265)',
      textMuted: 'oklch(0.50 0.02 265)',
      ring: 'oklch(0.55 0.22 265)',
    },
    darkColors: {
      canvas: 'oklch(0.20 0.03 260)',
      surface: 'oklch(0.24 0.03 260)',
      border: 'oklch(0.32 0.025 260)',
      primaryAccent: 'oklch(0.65 0.22 265)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.98 0 0)',
      textMuted: 'oklch(0.72 0.015 260)',
      ring: 'oklch(0.65 0.22 265)',
    },
    typography: {
      display: 'Vazirmatn, Inter, system-ui, sans-serif',
      body: 'Vazirmatn, Inter, system-ui, sans-serif',
      mono: 'Fira Code, monospace',
    },
    physics: {
      springStiffness: 320,
      dampingRatio: 0.88,
      lerpAlpha: '1 - Math.exp(-16 * dt)',
    },
  },
  APPLE_CUPERTINO: {
    id: 'APPLE_CUPERTINO',
    name: 'Apple Cupertino Fluid',
    tagline: 'Natural tinted light canvas, continuous squircle curvature, and frosted translucent chrome',
    colors: {
      canvas: 'oklch(0.975 0.005 250)',
      surface: 'oklch(1 0 0 / 0.78)',
      border: 'oklch(0.88 0.01 250 / 0.6)',
      primaryAccent: 'oklch(0.58 0.22 255)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.16 0.015 260)',
      textMuted: 'oklch(0.46 0.02 260)',
      ring: 'oklch(0.58 0.22 255)',
    },
    darkColors: {
      canvas: 'oklch(0.16 0.025 260)',
      surface: 'oklch(0.21 0.028 260 / 0.80)',
      border: 'oklch(0.35 0.02 260 / 0.45)',
      primaryAccent: 'oklch(0.66 0.21 255)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.98 0.004 250)',
      textMuted: 'oklch(0.72 0.015 260)',
      ring: 'oklch(0.66 0.21 255)',
    },
    typography: {
      display: '-apple-system, BlinkMacSystemFont, "SF Pro Display", Vazirmatn, Inter, sans-serif',
      body: '-apple-system, BlinkMacSystemFont, "SF Pro Text", Vazirmatn, Inter, sans-serif',
      mono: 'SF Mono, JetBrains Mono, monospace',
    },
    physics: {
      springStiffness: 260,
      dampingRatio: 0.86,
      lerpAlpha: '1 - Math.exp(-14 * dt)',
    },
  },
  CLAYMORPHISM: {
    id: 'CLAYMORPHISM',
    name: 'Claymorphism (3D Soft Tactile)',
    tagline: 'Tactile inflated surfaces with dual pillowy shadows and vibrant pastel accents',
    colors: {
      canvas: 'oklch(0.96 0.01 250)',
      surface: 'oklch(1 0 0)',
      border: 'oklch(1 0 0 / 0.8)',
      primaryAccent: 'oklch(0.58 0.22 265)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.24 0.03 260)',
      textMuted: 'oklch(0.50 0.02 260)',
      ring: 'oklch(0.58 0.22 265)',
    },
    darkColors: {
      canvas: 'oklch(0.20 0.03 260)',
      surface: 'oklch(0.25 0.03 260)',
      border: 'oklch(0.35 0.025 260)',
      primaryAccent: 'oklch(0.68 0.22 265)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.98 0 0)',
      textMuted: 'oklch(0.72 0.02 260)',
      ring: 'oklch(0.68 0.22 265)',
    },
    typography: {
      display: 'Vazirmatn, Plus Jakarta Sans, system-ui, sans-serif',
      body: 'Vazirmatn, Inter, system-ui, sans-serif',
      mono: 'JetBrains Mono, monospace',
    },
    physics: {
      springStiffness: 240,
      dampingRatio: 0.82,
      lerpAlpha: '1 - Math.exp(-14 * dt)',
    },
  },
  CINEMATIC_MOTION: {
    id: 'CINEMATIC_MOTION',
    name: 'Cinematic Motion & Depth',
    tagline: 'Light-first editorial showcase with high-contrast scrims, ambient media shelf, and OLED cockpit dark layer',
    colors: {
      canvas: 'oklch(0.99 0.002 250)',
      surface: 'oklch(0.975 0.004 250)',
      border: 'oklch(0.90 0.008 250)',
      primaryAccent: 'oklch(0.56 0.23 260)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.15 0.02 260)',
      textMuted: 'oklch(0.46 0.02 260)',
      ring: 'oklch(0.56 0.23 260)',
    },
    darkColors: {
      canvas: 'oklch(0.16 0.025 260)',
      surface: 'oklch(0.20 0.028 260)',
      border: 'oklch(0.32 0.025 260)',
      primaryAccent: 'oklch(0.68 0.22 260)',
      onPrimaryAccent: 'oklch(0.99 0 0)',
      textPrimary: 'oklch(0.98 0.004 250)',
      textMuted: 'oklch(0.72 0.015 260)',
      ring: 'oklch(0.68 0.22 260)',
    },
    typography: {
      display: 'Vazirmatn, Plus Jakarta Sans, Inter, sans-serif',
      body: 'Vazirmatn, Inter, system-ui, sans-serif',
      mono: 'JetBrains Mono, monospace',
    },
    physics: {
      springStiffness: 210,
      dampingRatio: 0.88,
      lerpAlpha: '1 - Math.exp(-10 * dt)',
    },
  },
};

/** Easing curves adhering to Vibe UI motion standards */
export const MOTION_CURVES = {
  naturalSpring: 'cubic-bezier(0.16, 1, 0.3, 1)',
  responsiveSnap: 'cubic-bezier(0.25, 1, 0.5, 1)',
  crispEnter: 'cubic-bezier(0, 0, 0.2, 1)',
  crispExit: 'cubic-bezier(0.4, 0, 1, 1)',
} as const;

/** Relative luminance formula conforming to WCAG 2.2 */
export function getRelativeLuminance(r: number, g: number, b: number): number {
  const transform = (c: number) => {
    const s = c / 255;
    return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
  };
  return 0.2126 * transform(r) + 0.7152 * transform(g) + 0.0722 * transform(b);
}

/** Contrast ratio between two luminance values */
export function getContrastRatio(lumA: number, lumB: number): number {
  const l1 = Math.max(lumA, lumB);
  const l2 = Math.min(lumA, lumB);
  return (l1 + 0.05) / (l2 + 0.05);
}

// Re-export Component Registry and templates
export { COMPONENT_REGISTRY, type ComponentTemplate } from './registry/components';
export { auditCode, type AuditResult, type AuditFinding } from './audit';
export { startMcpServer } from './mcp';
