# Prompt 02: Create The First Figma Button (Claude Code)

```text
Use the Figma MCP server to create a Button component set on the Components page.
Load /figma-use and /figma-generate-library before creating components.
Build design tokens (color, spacing, radius, typography) as Figma variables on the
Foundations page first, then bind the Button to those variables.

Create a component set named Button with these variants:
1. Button / Primary / Medium
2. Button / Secondary / Medium
3. Button / Ghost / Medium
4. Button / Danger / Medium

Design guidance:
- Medium height: 40px
- Horizontal padding: 16px
- Border radius: 8px
- Font: Inter Medium 14px
- Text: Confirm calculation
- Primary uses a strong brand teal
- Secondary uses white background, neutral border, dark text
- Ghost uses transparent background and neutral text
- Danger uses red background and white text
- Use auto layout and bind colors/spacing/radius to variables
- Name layers clearly

Add a note next to the component set:
"Maps to src/components/Button.vue. Use variant and size props instead of recreating raw buttons."

Do not create other components yet.
```
