# Figma × Claude Code Loan Course

A parallel track of the loan course that uses **Claude Code** (with the official Figma
MCP server) instead of Codex. The teaching content, design specs, and end state are the
same; only the agent and its tooling differ.

The project starts intentionally simple:

- One Vue page, a working loan calculator
- No reusable component system yet
- No root `CLAUDE.md` operating manual, no `docs/figma-mapping.md`
- Buttons, cards, and status messages styled directly in the page

## What's different from the Codex track

| Codex track | Claude Code track |
| --- | --- |
| `docs/prompt/*.md` | `docs/prompt-claude/*.md` |
| `AGENTS.md` operating manual | `CLAUDE.md` operating manual |
| `docs/reference/AGENTS.initial.md` | `docs/reference/CLAUDE.initial.md` |
| "Use Figma MCP" | `plugin:figma` MCP server via `/plugin`, with the `/figma-use`, `/figma-generate-library`, and `/figma-generate-design` skills |
| Codex CLI | Claude Code (task list for multi-step prompts) |

`docs/reference/figma-mapping.initial.md` is tool-agnostic and shared by both tracks.

## Course Flow

1. Start with the unstructured loan calculator.
2. Create a Figma file with `Foundations`, `Components`, and `Screens`.
3. Design the first Button component in Figma (tokens first, bound to variables).
4. Copy `CLAUDE.initial.md` → `CLAUDE.md` and `figma-mapping.initial.md` → `docs/figma-mapping.md`.
5. Use the prompts in `docs/prompt-claude` to create components with the Figma MCP server.
6. Generate Vue components from the Figma component designs.
7. Refactor the calculator page to use mapped Vue components.
8. Improve the Button using the Alive / superellipse design idea.
9. Use ChoiceCard for loan-purpose selection.
10. Extend the flow with Loan Purpose and Loan Review screens.
11. (Advanced) Automate design tokens so the Figma variables are the single source of
    truth — `docs/prompt-claude/14-token-automation.md`. Works on Professional via the
    Figma MCP (the Variables REST API and Code Connect are Enterprise-only).
12. (Foundational) Verify design → code fidelity — render the app, screenshot it, and
    compare side by side with the Figma screen — `docs/prompt-claude/15-verify-fidelity.md`.

## Run it as a 1-hour workshop

`docs/workshop-1hr.md` is the run of show: nine paced beats, a fresh "aha" every few
minutes, modes rotating (watch · do · reveal · compare · play), with two interactive peaks
(the Alive Button and a live token recolor). The slide deck `slides/figma-claude-code-loan-course.pptx`
includes a matching Agenda slide and a Fidelity Check slide.

Choose a routing approach before the multi-screen flow:

- **Beginner path:** dependency-free, simple page state in `App.vue`.
- **Production-style path:** add `vue-router` and move screens into `src/pages`.

## Connect Figma

```bash
/plugin            # connect the plugin:figma MCP server
```

Load the relevant skill before each Figma write:
`/figma-use` (all writes), `/figma-generate-library` (components/variables),
`/figma-generate-design` (full screens).

## Run The Starting Point

```bash
npm install
npm run dev
```

## Finished Reference Build

The completed end state of this track (run through all 15 prompts) lives in `solution/`,
self-contained so you can compare against the starting point:

```bash
cd solution
npm install
npm run dev
```

It includes the design tokens, the six mapped components, the vue-router screen flow, the
Alive superellipse Button, and the restrained palette. See `solution/README.md`.

## Teaching Files

- `docs/reference/CLAUDE.initial.md`
- `docs/reference/figma-mapping.initial.md`
- `docs/prompt-claude/*.md`
- `docs/research/xiaomi-alive-design-links.md`
- `docs/alive-button-preview.html`
- `slides/figma-claude-code-loan-course.pptx`
