# Prompt 10: Check Page Component Coverage (Claude Code)

```text
Inspect the loan calculator page and verify it follows the Figma mapping rules.

Check:
- No raw <button> in page files.
- No raw card-like divs where Card.vue should be used.
- No raw alert/status boxes where StatusBanner.vue should be used.
- All user actions use Button.vue.
- The page structure can be traced back to Figma components.
- The calculator flow separates calculation from navigation:
  - Confirm calculation only reveals repayment details.
  - Continue appears or becomes active after calculation.
  - Continue navigates to Loan Purpose.
- Back/Continue buttons in later pages are wired to real state changes, not static UI only.

Then compare against the Figma Screens page.

Report:
1. Elements that are correctly mapped.
2. Elements that are still custom.
3. Any missing Figma component that should be added.
4. Any broken or missing page-flow behavior.
```
