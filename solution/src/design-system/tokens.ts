/**
 * Design tokens.
 *
 * `color`, `space`, and `radius` are GENERATED from the Figma variables — see
 * `tokens.generated.ts`, produced by `npm run tokens` from `tokens.figma.json`
 * (exported from Figma via the MCP plugin API). Do not edit those by hand.
 *
 * `font` (mirrors the Figma text styles) and `shadow` (code-only elevation) are
 * authored here because they are not Figma variables in this project.
 */
import { color, radius, space } from './tokens.generated';

export { color, radius, space };

export const font = {
  family:
    "'Inter', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
  weight: { regular: 400, medium: 500, semibold: 600 },
  style: {
    headingXl: { size: 28, lineHeight: 34, weight: 600 },
    headingL: { size: 22, lineHeight: 28, weight: 600 },
    headingM: { size: 18, lineHeight: 24, weight: 600 },
    titleS: { size: 16, lineHeight: 22, weight: 600 },
    bodyM: { size: 15, lineHeight: 22, weight: 400 },
    bodyS: { size: 13, lineHeight: 18, weight: 400 },
    labelM: { size: 14, lineHeight: 20, weight: 500 },
    eyebrow: { size: 12, lineHeight: 16, weight: 600, letterSpacing: 0.8 },
  },
} as const;

export const shadow = {
  sm: '0 1px 2px rgb(15 23 42 / 0.06)',
  md: '0 8px 24px rgb(15 23 42 / 0.1)',
  lg: '0 16px 40px rgb(15 23 42 / 0.14)',
  button: '0 1px 2px rgb(15 23 42 / 0.08), 0 8px 18px rgb(15 23 42 / 0.1)',
  buttonHover: '0 2px 4px rgb(15 23 42 / 0.1), 0 12px 24px rgb(15 23 42 / 0.14)',
} as const;

export const tokens = { color, space, radius, font, shadow } as const;
export default tokens;
