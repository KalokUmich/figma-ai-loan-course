# CLAUDE.md

This file teaches Claude Code (and other AI coding agents) how to work inside this
repository. It is the Claude Code counterpart of `AGENTS.initial.md` — copy it to the
repo root as `CLAUDE.md` during the course.

Treat it as the local operating manual for the project.

## Why this file is `CLAUDE.md` (not `AGENTS.md`)

Claude Code automatically loads **`CLAUDE.md`** at the start of a session — it does **not**
read `AGENTS.md`. Codex (and some other agents) read `AGENTS.md`; this file is the Claude Code
counterpart, carrying the same rules. See `docs/reference/AGENTS.initial.md` for the Codex version.

If you want one repo to serve **both** Codex and Claude Code, keep a single source and bridge it
so the rules never drift apart:

- **Import (recommended, cross-platform)** — put `@AGENTS.md` on the first line of `CLAUDE.md`,
  then add any Claude Code-only notes below it. Claude Code pulls in `AGENTS.md` at session start.
- **Symlink (macOS / Linux)** — `ln -s AGENTS.md CLAUDE.md` (on Windows use the `@AGENTS.md` import).
- Running **`/init`** in a repo that already has an `AGENTS.md` reads it and folds the relevant
  parts into the generated `CLAUDE.md`.

## Project Goal

This project is a beginner-friendly Vue 3 loan product demo that teaches how a messy
starting UI can evolve into a component-driven design system workflow with Figma and
Claude Code.

Keep the project minimal, readable, and production-style. Prefer clear code over clever
code.

## Figma Context

Add the course Figma file link here after creating it:

```text
Figma file: <paste your Figma file URL>
Pages: Foundations, Components, Screens
```

Claude Code reaches Figma through the official Figma MCP server (the `plugin:figma`
plugin). Connect it once with `/plugin`, then:

- Load the `/figma-use` skill before any `use_figma` write.
- Load `/figma-generate-library` before creating components or variables.
- Load `/figma-generate-design` before building a full screen from components.

Use the file link above whenever a prompt asks Claude to inspect or update the course
Figma file.

## Architecture Rules

- Use Vue 3 single-file components with TypeScript (`<script setup>`).
- Keep app screens in `src/pages` once pages are introduced.
- Keep reusable UI primitives in `src/components`.
- Keep design tokens and design-system helpers in `src/design-system`.
- Keep global CSS in `src/styles`.
- Prefer small, focused files that a beginner can read in one sitting.

## Component Usage Rules

- Reuse existing components before creating new ones.
- Never create raw HTML buttons in app pages if `Button.vue` exists.
- Use `Button.vue` for user actions, including submit, save, cancel, and destructive actions.
- Use `ChoiceCard.vue` for single-select option cards, such as loan purpose choices.
- Use `Card.vue` for grouped content once it exists.
- Use `StatusBanner.vue` for feedback, warnings, and success messages once it exists.
- Use `Input.vue` for labelled form fields once it exists.
- Use `Modal.vue` for confirmation or review overlays once it exists.
- If a component needs a new variant, add the variant to the component API instead of
  duplicating page-level markup.

## Styling Rules

- Use design tokens when they exist (`src/design-system/tokens.ts`, mirrored from the
  Figma `Foundations` variables).
- Avoid one-off colors when a token already exists.
- Preserve consistent spacing and typography.
- Prefer readable component props over clever abstractions.

## Claude Code Workflow Rules

- Read existing code before editing it.
- Read `docs/figma-mapping.md` before translating Figma UI into Vue code.
- Make the smallest change that solves the teaching step.
- Do not add libraries unless the project clearly needs them.
- After changing UI behavior, run `npm run build` when dependencies are installed.
- Use the task list for multi-step prompts so the class can follow progress.

## What Not To Do

- Do not create duplicate button, choice card, card, or banner markup after those
  components exist.
- Do not optimize for framework tricks at the expense of teaching value.
- Do not skip the mapping document when implementing from Figma.
