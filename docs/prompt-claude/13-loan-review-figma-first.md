# Prompt 13: Add Loan Review Figma First (Claude Code)

```text
Create a Loan Review screen in Figma before changing local code. Load /figma-use and
/figma-generate-design; build from instances of the existing components.

Use the same routing approach selected in Prompt 12 (page state, or vue-router + src/pages).

Screen:
- Name: Loan Review
- Page: Screens
- Desktop size: 1440 x 1024

Content:
- Header: Review your loan estimate
- StatusBanner: Pre-check complete
- Left card: applicant and loan details
- Right card: payment summary
- Another card: AI workflow notes
- Primary Continue button
- Secondary Back button that returns to Loan Purpose

Rules:
- Use existing Figma components wherever possible.
- Preserve component mapping:
  - Button -> Button.vue
  - Card -> Card.vue
  - StatusBanner -> StatusBanner.vue
  - Input -> Input.vue when form fields exist
- Do not recreate mapped components manually.

After creating the Figma screen:
- Read it with the Figma MCP server.
- Generate or update local Vue code.
- Run npm run build.
- Verify no raw buttons or unmapped cards were introduced.
- Verify page flow:
  - Calculator Confirm reveals details but does not navigate.
  - Calculator Continue goes to Loan Purpose.
  - Loan Purpose Continue goes to Loan Review.
  - Loan Review Back returns to Loan Purpose.
  - No Back button is left as a static visual-only button.
```
