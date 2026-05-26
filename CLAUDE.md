# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Purpose

This is a **teaching project** for a course that demonstrates how Codex (or other AI coding agents) can bridge Figma design systems and local Vue 3 code. The starting state is intentionally unstructured — one Vue page (`src/App.vue`) containing a working loan calculator with inline styles, no reusable components, and no root `AGENTS.md` or `docs/figma-mapping.md`. The class progressively improves it into a component-driven design system workflow.

Because this is teaching material, **preserve the intentional simplicity of the starting point**. Do not pre-emptively introduce abstractions (components, routing, design tokens, Tailwind, etc.) that the course is meant to teach the student to add. The course steps live in `docs/prompt/01-*.md` through `docs/prompt/13-*.md` and `README.md` — read them before refactoring so you don't skip ahead.

## Commands

```bash
npm install         # one-time setup
npm run dev         # Vite dev server
npm run build       # vue-tsc --noEmit && vite build
npm run typecheck   # vue-tsc --noEmit (type check only)
npm run preview     # preview built output
```

There is no test runner and no linter configured.

## Architecture

- Vue 3 + TypeScript (SFC, `<script setup>`) built with Vite. Single entry: `src/main.ts` → `src/App.vue`. Global CSS in `src/styles/main.css`.
- The repo deliberately ships **without** `src/components/`, `src/pages/`, `src/design-system/`, or routing. These directories appear later as the course progresses. The target architecture (once the course is followed) is documented in `docs/reference/AGENTS.initial.md`:
  - `src/pages/` for screens, `src/components/` for reusable UI primitives, `src/design-system/` for tokens.
- When the course reaches the multi-screen flow, two routing paths are offered (see `README.md`): a beginner path using page state in `App.vue`, or a production-style path using `vue-router` with `src/pages/`. Ask the user which path before adding routing.
- A **completed reference build** of the Claude Code track lives in `solution/` (self-contained: `cd solution && npm install && npm run dev`). It is the finished end state of the course — do **not** treat it as the starting point, edit the root `src/` to match it, or copy it into the root when teaching from scratch. The root `src/` must stay the pristine starting point.

## Figma Mapping Contract (Soft Code Connect)

Once the course copies `docs/reference/figma-mapping.initial.md` to `docs/figma-mapping.md` (course step 4), that file becomes the authoritative mapping between Figma components and Vue components — used in place of official Figma Code Connect, which the course assumes is unavailable. When implementing UI from Figma:

- Read `docs/figma-mapping.md` first if it exists.
- Translate Figma `Button` instances to `src/components/Button.vue` (props: `variant`, `size`, `disabled`, `loading`).
- Translate Figma `ChoiceCard` instances to `src/components/ChoiceCard.vue` (props: `modelValue`, `name`, `value`, `label`, `description`, `disabled`).
- Never recreate button or choice-card markup in pages once those components exist; extend the component API instead of duplicating page-level styling.

## Teaching Materials Layout

- `docs/prompt/` — numbered prompts students paste into Codex, in order. They define the course flow; treat them as the source of truth for "what step are we on."
- `docs/reference/AGENTS.initial.md`, `docs/reference/figma-mapping.initial.md` — templates copied into the repo root / `docs/` during the course. Do not edit these reference copies when doing course work; edit the copies students create.
- `docs/research/`, `docs/alive-button-preview.html` — background for the "Alive / superellipse" button redesign step.
- `slides/figma-codex-loan-course.pptx` — course slides.
