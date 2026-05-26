# CLAUDE.md

Operating manual for Claude Code in this repository (the Claude Code counterpart of
`AGENTS.md`). Read this before doing course work.

## Project Goal

Beginner-friendly Vue 3 loan product demo that shows how a messy starting UI evolves
into a component-driven design system workflow with Figma and Claude Code. Keep it
minimal, readable, and production-style. Clear over clever.

## Figma Context

```text
Figma file: https://www.figma.com/design/GDhvUGEFa6kIuPrsMqp3io
Pages:
  - Foundations  → variables (Primitives + Color semantic) and text styles
  - Components    → Button, Card, StatusBanner, Input, Modal, ChoiceCard
  - Screens       → Loan Purpose, Loan Review
```

Reach Figma through the official Figma MCP server (`plugin:figma`). Load `/figma-use`
before any `use_figma` write, `/figma-generate-library` before creating components or
variables, and `/figma-generate-design` before assembling a full screen.

The Figma `Foundations` page is the source of truth for design tokens; `src/design-system/tokens.ts`
mirrors it. The `Color` collection aliases primitives, so change a primitive once and
every semantic token follows.

## Architecture

- Vue 3 SFC + TypeScript (`<script setup>`), built with Vite.
- `src/pages/` — screens, mounted through `vue-router` (`src/router.ts`).
- `src/components/` — reusable UI primitives mapped from Figma.
- `tokens.figma.json` + `scripts/build-tokens.mjs` — tokens are the single source of
  truth, exported from Figma variables (MCP plugin API) and generated via `npm run tokens`
  into `tokens.generated.css` / `tokens.generated.ts`. Edit Figma → re-export → regenerate;
  never hand-edit the generated files.
- `src/design-system/tokens.ts` — re-exports generated `color`/`space`/`radius`, adds
  code-only `font` / `shadow`.
- `src/styles/main.css` — `@import './tokens.generated.css'` + code-only tokens + resets.
- Single entry: `src/main.ts` → `App.vue` (router outlet).

## Component Usage Rules

- Reuse existing components before creating new ones.
- Never use a raw `<button>` in a page — use `Button.vue`.
- `Button.vue` for every action (submit, save, cancel, destructive).
- `ChoiceCard.vue` for single-select option cards (e.g. loan purpose).
- `Card.vue` for grouped content and layout sections.
- `StatusBanner.vue` for feedback, warning, success, error, and info messages.
- `Input.vue` for labelled form fields.
- `Modal.vue` for confirmation or review overlays.
- A new visual need → extend a component's props, never duplicate markup in a page.

## Styling Rules

- Use tokens from `src/design-system/tokens.ts` (color / spacing / radius / shadow / typography).
- No one-off colors when a token exists.
- Keep spacing and typography consistent with the Figma ramp.
- Readable props over clever abstractions.

## Page Flow Contract

- **Calculator** — `Confirm calculation` only reveals repayment details (it must NOT
  navigate). A separate `Continue` button appears after the calculation and navigates to
  Loan Purpose.
- **Loan Purpose** — `Continue` stays disabled until a purpose is selected. `Back`
  returns to Calculator; `Continue` goes to Loan Review.
- **Loan Review** — `Back` returns to Loan Purpose. Every Back/Continue is wired to a
  real route change, never a static visual-only button.

## Claude Code Workflow Rules

- Read existing code before editing it.
- Read `docs/figma-mapping.md` before translating Figma UI into Vue.
- Make the smallest change that solves the step.
- No new libraries unless clearly needed.
- After changing UI behavior, run `npm run build`.

## Commands

```bash
npm install      # setup
npm run dev      # Vite dev server
npm run build    # vue-tsc --noEmit && vite build
npm run typecheck
npm run preview
```

## What Not To Do

- No duplicate button / choice card / card / banner / input markup once components exist.
- No framework tricks at the expense of teaching value.
- Never skip the mapping document when implementing from Figma.
