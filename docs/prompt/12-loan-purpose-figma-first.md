# Prompt 12: Add Loan Purpose Figma First

```text
Create a new screen in Figma before changing local code.

Goal:
After the calculator shows repayment details, the customer should click a separate Continue button to go to a Loan Purpose page.

Routing choice:
- If the class is staying dependency-free, implement this as a simple page state in `App.vue`.
- If the class wants a production-style structure, add `vue-router` and move screens into `src/pages`.
- Pick one approach before editing code, then keep that approach through Loan Review.

Important flow rule:
- The calculator Confirm calculation button must only reveal loan details.
- The calculator Continue button should be the action that navigates to Loan Purpose.

Screen:
- Name: Loan Purpose
- Page: Screens
- Desktop size: 1440 x 1024

Content:
- Header: Choose a loan purpose
- StatusBanner: Step 2 of 3
- Card: Loan purpose
- Six choices:
  1. Debt Consolidation
  2. One Time Purchase
  3. Student Loan
  4. Car
  5. House
  6. Other
- Continue button starts disabled in the default design.
- Also create a selected-state version or note showing that Continue becomes active after a choice is selected.
- Add a secondary Back button that returns to the calculator page.

Rules:
- Use existing Figma components wherever possible.
- Use the existing ChoiceCard component for the six loan purpose choices.
- If ChoiceCard does not exist yet, create it on the Components page before building this screen.
- Do not draw buttons, cards, or status banners from raw rectangles when components exist.
- Name layers clearly.

After creating the Figma screen, update local Vue code to match it.
Then run npm run build and verify the page flow:
1. Calculator Confirm reveals repayment details.
2. Calculator Continue opens Loan Purpose.
3. Loan Purpose Back returns to Calculator.
4. Loan Purpose Continue stays disabled until a purpose is selected.
```
