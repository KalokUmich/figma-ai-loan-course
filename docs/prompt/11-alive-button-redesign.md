# Prompt 11: Redesign Button With Alive Principles

```text
Read:
- src/components/Button.vue
- src/design-system/tokens.ts
- docs/figma-mapping.md
- docs/research/xiaomi-alive-design-links.md

The current Button feels too rigid and generic.

Borrow the design thinking from Kenya Hara's Xiaomi "Alive" redesign:
- soft balance between square and circle
- superellipse-like geometry
- subtle life and responsiveness
- calm but tactile action feedback

Do not copy Xiaomi branding.

Instead, redesign our Button component so the page visibly feels more reassuring,
interesting, and product-quality.

Design goals:
- Alive: the button should feel gently responsive, not static.
- Trustworthy: it should feel calm and safe enough for a fintech action.
- Tactile: hover and press states should make the button feel touchable.
- Reassuring: loading and disabled states should clearly communicate what is happening.
- Memorable: the audience should notice the improvement when refreshing the page.

Suggested interaction ideas:
- Use a softer `radius.button` token, closer to a superellipse feel.
- Add a subtle layered shadow so the primary button feels lifted but not flashy.
- Add a soft highlight or tonal shift on hover, like the surface is waking up.
- Add a gentle press state with a tiny scale/translate change.
- Add a short loading treatment that feels calm, such as a small spinner plus stable text spacing.
- Respect `prefers-reduced-motion`; reduce or remove motion for users who prefer less animation.
- Keep transitions short and subtle, around 150-220ms.

Make the change visible in the loan calculator page:
- The primary Confirm calculation / Continue action should clearly show the new alive behavior.
- The page should still feel like a serious loan product, not a game or marketing landing page.
- Do not add decorative blobs, random gradients, or unrelated illustrations.

Implementation requirements:
- Keep the public Button API unchanged:
  - `variant`
  - `size`
  - `disabled`
  - `loading`
  - slot content
- Keep all existing variants:
  - `primary`
  - `secondary`
  - `danger`
  - `ghost`
- Preserve accessibility:
  - visible focus state
  - disabled behavior
  - loading state with screen-reader text
  - no motion-only feedback
- Use design tokens for color, spacing, radius, shadow, and typography.
- If a new visual value is needed, add it to `src/design-system/tokens.ts` first.
- Do not introduce external animation or UI libraries.
- Keep the code beginner-friendly.

Figma requirements:
- Update the Figma Button component set to match the new Button design.
- Keep the component set named `Button`.
- Preserve variants and naming:
  - Button / Primary / Medium
  - Button / Secondary / Medium
  - Button / Ghost / Medium
  - Button / Danger / Medium
- Add or update a small Figma note:
  "Alive Button maps to src/components/Button.vue. Preserve variant, size, disabled, and loading props."

Quality bar:
- After the change, refreshing the local page should make the button feel noticeably more polished.
- The improvement should be easy to explain in class:
  "Before, the button was a static rectangle. After, it became a calm action surface with shape, feedback, and confidence."
- Avoid over-designing. The result should feel designed, not noisy.

Optional extra, only if it stays simple:
- Add a tiny success feedback moment after calculation, such as a StatusBanner update or button loading state, so students can see how Button and StatusBanner work together.

After editing:
- Run npm run build.
- Show or describe how to test the interaction in the browser.
- Explain what changed and why.
- Explain how the new design still follows docs/figma-mapping.md and AGENTS.md.
```
