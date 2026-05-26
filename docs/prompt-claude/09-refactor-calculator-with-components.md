# Prompt 09: Refactor The Loan Calculator With Components (Claude Code)

Ask which routing approach to use before editing (see README-claude.md). The reference
run uses the production-style path: `vue-router` with screens in `src/pages`.

```text
Refactor the existing loan calculator page to use the mapped Vue components.

Before editing, read:
- CLAUDE.md
- docs/figma-mapping.md
- src/components/Button.vue
- src/components/Card.vue
- src/components/StatusBanner.vue
- src/components/Input.vue
- src/design-system/tokens.ts

Rules:
- Do not use raw <button> in page files.
- Do not use raw card-like div containers when Card.vue can express the design.
- Do not use raw status/notice containers when StatusBanner.vue can express the design.
- Preserve the existing calculator behavior:
  - amount from 2000 to 20000
  - repayment time from 12 to 60 months
  - default interest rate 20%
- Use a two-step calculator interaction:
  - Confirm calculation reveals the repayment cycle and loan details.
  - Confirm calculation must NOT navigate to the next page.
  - Show a separate Continue button only after the calculation is visible.
  - Continue should move the user to the Loan Purpose page.
- Keep the calculated result visible before navigation.
- Keep the page beginner-friendly.

After editing:
- Run npm run build.
- Explain which raw UI elements were replaced.
- Confirm every key page element maps to a Figma component.
- Confirm that Confirm calculation and Continue are separate actions.
```
