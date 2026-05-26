# Prompt 12: Add Loan Purpose Figma First (Claude Code)

```text
Create a new screen in Figma before changing local code. Load /figma-use and
/figma-generate-design; build the screen from instances of the existing components.

Goal:
After the calculator shows repayment details, the customer clicks a separate Continue
button to go to a Loan Purpose page.

Routing choice:
- Dependency-free: simple page state in App.vue.
- Production-style: add vue-router and move screens into src/pages.
- Pick one approach before editing code, then keep it through Loan Review.

Important flow rule:
- The calculator Confirm calculation button must only reveal loan details.
- The calculator Continue button navigates to Loan Purpose.

Screen:
- Name: Loan Purpose
- Page: Screens
- Desktop size: 1440 x 1024

Content:
- Header: Choose a loan purpose
- StatusBanner: Step 2 of 3
- Card: Loan purpose
- Six choices: Debt Consolidation, One Time Purchase, Student Loan, Car, House, Other
- Continue button starts disabled in the default design.
- Show (or note) that Continue becomes active after a choice is selected.
- Secondary Back button that returns to the calculator page.

Rules:
- Use existing Figma components wherever possible (ChoiceCard for the six choices).
- If ChoiceCard does not exist yet, create it on the Components page first.
- Do not draw buttons, cards, or status banners from raw rectangles when components exist.
- Name layers clearly.

After creating the Figma screen, update local Vue code to match it.
Then run npm run build and verify the page flow:
1. Calculator Confirm reveals repayment details.
2. Calculator Continue opens Loan Purpose.
3. Loan Purpose Back returns to Calculator.
4. Loan Purpose Continue stays disabled until a purpose is selected.
```
