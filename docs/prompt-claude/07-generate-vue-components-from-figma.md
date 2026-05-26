# Prompt 07: Generate Vue Components From Figma (Claude Code)

```text
Use the Figma MCP server to read every component design on the Components page
(get_variable_defs for tokens, get_design_context / get_screenshot per component).

Then generate local Vue components that match the Figma component designs:
- src/components/Button.vue
- src/components/Card.vue
- src/components/StatusBanner.vue
- src/components/Input.vue
- src/components/Modal.vue
- src/components/ChoiceCard.vue

Also create:
- src/design-system/tokens.ts (mirror the Figma Foundations variables)
- matching CSS custom properties in src/styles/main.css

Rules:
- Use Vue 3 with TypeScript and <script setup>.
- Keep components beginner-friendly.
- Use props that match docs/figma-mapping.md.
- Use real radio semantics inside ChoiceCard instead of styling Button as a choice control.
- Use design tokens for color, spacing, radius, and typography.
- Do not introduce unnecessary libraries (plain CSS + tokens, no Tailwind unless asked).
- Do not rewrite the calculator page yet.

After editing, run npm run build.
```
