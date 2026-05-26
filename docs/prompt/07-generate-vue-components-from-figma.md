# Prompt 07: Generate Vue Components From Figma

```text
Use Figma MCP to read every component design on the Components page.

Then generate local Vue components that match the Figma component designs:
- src/components/Button.vue
- src/components/Card.vue
- src/components/StatusBanner.vue
- src/components/Input.vue
- src/components/Modal.vue
- src/components/ChoiceCard.vue

Also create:
- src/design-system/tokens.ts
- Tailwind configuration if needed

Rules:
- Use Vue 3 with TypeScript.
- Keep components beginner-friendly.
- Use props that match docs/figma-mapping.md.
- Use real radio semantics inside ChoiceCard instead of styling Button as a choice control.
- Use design tokens for color, spacing, radius, and typography.
- Do not introduce unnecessary libraries.
- Do not rewrite the calculator page yet.

After editing, run npm run build.
```
