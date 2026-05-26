# Prompt 01: Create The Figma File (Claude Code)

Connect the Figma MCP server first with `/plugin` (the `plugin:figma` plugin).

```text
Use the Figma MCP server to create a Figma design file for this course.
Load the /figma-use skill before any use_figma write.

Create three pages:
1. Foundations
2. Components
3. Screens

On Foundations, add a small note:
"This page will hold colors, spacing, radius, and typography tokens."

On Components, add a small note:
"Reusable Figma components will live here."

On Screens, add a small note:
"The first frame of the loan calculator will live here before it is rebuilt with components."

Do not create the component library yet. Keep this step simple and beginner-friendly.

After creating the file, give me the Figma URL so I can paste it into
docs/reference/CLAUDE.initial.md before copying that file to CLAUDE.md.
```
