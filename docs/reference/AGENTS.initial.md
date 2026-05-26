# AGENTS.md

This file teaches Codex and other AI coding agents how to work inside this
repository.

Treat it as the local operating manual for the project.

## Project Goal

This project is a beginner-friendly Vue 3 loan product demo that teaches how a
messy starting UI can evolve into a component-driven design system workflow with
Figma and Codex.

Keep the project minimal, readable, and production-style. Prefer clear code over
clever code.

## Figma Context

Add the course Figma file link here after creating it:

```text
Figma file: <paste your Figma file URL>
Pages: Foundations, Components, Screens
```

Codex should use this link when a prompt asks it to inspect or update the course
Figma file through Figma MCP.

## Architecture Rules

- Use Vue 3 single-file components with TypeScript.
- Keep app screens in `src/pages` once pages are introduced.
- Keep reusable UI primitives in `src/components`.
- Keep design tokens and design-system helpers in `src/design-system`.
- Keep global CSS and Tailwind layers in `src/styles` if Tailwind is added.
- Keep learning material and integration notes in `docs`.
- Prefer small, focused files that a beginner can read in one sitting.

## Component Usage Rules

- Reuse existing components before creating new ones.
- Never create raw HTML buttons in app pages if `Button.vue` exists.
- Use `Button.vue` for user actions, including submit, save, cancel, and destructive actions.
- Use `ChoiceCard.vue` for single-select option cards, such as loan purpose choices.
- Use `Card.vue` for grouped content once it exists.
- Use `StatusBanner.vue` for feedback, warnings, and success messages once it exists.
- If a component needs a new variant, add the variant to the component API instead of duplicating page-level markup.

## Styling Rules

- Use design tokens when they exist.
- Avoid one-off colors when a token already exists.
- Preserve consistent spacing and typography.
- Prefer readable component props over clever abstractions.

## Codex Workflow Rules

- Read existing code before editing it.
- Read `docs/figma-mapping.md` before translating Figma UI into Vue code.
- Make the smallest change that solves the teaching step.
- Do not add libraries unless the project clearly needs them.
- After changing UI behavior, run `npm run build` when dependencies are installed.

## What Not To Do

- Do not create duplicate button, choice card, card, or banner markup after those components exist.
- Do not optimize for framework tricks at the expense of teaching value.
- Do not skip the mapping document when implementing from Figma.
