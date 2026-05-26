# Figma Codex Loan Course

This is a teaching project for learning how Codex can bridge Figma design systems
and local Vue code.

The project starts intentionally simple:

- One Vue page
- A working loan calculator
- No reusable component system yet
- No root `AGENTS.md`
- No root `docs/figma-mapping.md`
- Buttons, cards, and status messages are styled directly in the page

That starting point gives the class something real to improve.

## Course Flow

1. Start with the unstructured loan calculator.
2. Create a Figma file with `Foundations`, `Components`, and `Screens`.
3. Design the first Button component in Figma.
4. Copy the reference `AGENTS.md` and `figma-mapping.md` into the project root.
5. Use the prompts in `docs/prompt` to create components with Figma MCP.
6. Ask Codex to generate Vue components from Figma component designs.
7. Refactor the calculator page to use mapped Vue components.
8. Improve the Button using the Alive / superellipse design idea.
9. Use ChoiceCard for loan-purpose selection instead of making buttons pretend to be radio choices.
10. Extend the flow with Loan Purpose and Loan Review screens.

When the course reaches the multi-screen flow, choose one routing approach before
students edit code:

- Beginner path: keep the app dependency-free and use a simple page state in
  `App.vue`.
- Production-style path: add `vue-router` and move screens into `src/pages`.

## Run The Starting Point

```bash
npm install
npm run dev
```

## Teaching Files

- `docs/reference/AGENTS.initial.md`
- `docs/reference/figma-mapping.initial.md`
- `docs/prompt/*.md`
- `docs/research/xiaomi-alive-design-links.md`
- `docs/alive-button-preview.html`
- `slides/figma-codex-loan-course.pptx`
