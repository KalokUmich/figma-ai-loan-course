# Prompt 15: Verify Design → Code Fidelity (Claude Code)

Foundational step, and the heart of the whole course: **Figma is the source of truth, so the
last question is always "did the code faithfully reflect it?"** Generation is not the finish
line — verification is. This makes "faithful" measurable instead of a vibe.

## Purpose (one line)

**Render the code, screenshot it, put it beside the Figma screen, and close the gaps — in code.**

## The loop

```
  Figma screen (truth)          Running app                 Compare
  get_screenshot         ──►    screenshot the page  ──►    side by side  ──►  fix in CODE
        ▲                                                                          │
        └───────────────────────── re-verify ─────────────────────────────────────┘
```

## The prompt

```text
Verify that the running app faithfully reflects the Figma design. Figma is the source of
truth — when they disagree, fix the code (or flag Figma if the design itself is wrong),
never paper over it with a one-off value.

1. Run the app: npm run dev. Note the screen URL (e.g. /loan-purpose).
2. Screenshot the rendered screen:
   - Use the run/verify skill, or a headless browser, e.g.
     google-chrome --headless=new --screenshot=/tmp/app.png --window-size=1280,1000 <url>
3. Screenshot the matching Figma screen with the Figma MCP (get_screenshot on the frame).
4. Put them side by side and compare, in this order:
   - Layout & spacing — do gaps/paddings match the spacing tokens?
   - Color — are fills/text/borders the mapped tokens (not stray hexes)?
   - Components & variants — right Button variant/size, ChoiceCard state, StatusBanner tone?
   - Typography — sizes/weights match the Figma text styles?
   - Corners & elevation — superellipse Button, radii, shadows.
5. List every discrepancy as "Figma says X, code shows Y".
6. Fix in code/tokens (reuse components and tokens; do not hardcode). Re-run the build.
7. Re-screenshot and confirm the gap is closed.

Report: a short table of checks (pass / fixed / Figma-needs-change), with the before/after
screenshots referenced.
```

## What students should take away

- **Generation ≠ done.** The valuable, reviewable step is checking the reflection — the same
  discipline as a build check or a test.
- **Direction of fixes encodes the contract:** disagreements are resolved toward Figma (the
  source of truth) by changing code/tokens — not by quietly editing the design to match a bug.
- This loop is what lets a team trust "AI built it from Figma": there is evidence it matches.
- In a mature setup this becomes **automated visual regression** (Playwright / Chromatic) in CI;
  the manual side-by-side here is the transparent, teachable version of that.
