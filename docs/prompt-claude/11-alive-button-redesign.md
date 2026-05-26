# Prompt 11: Redesign Button With Alive Principles (Claude Code)

## Design-first order (important)

Figma is the source of truth, so design the Alive button **in Figma first**, then make the
code match — not the other way around. Figma expresses "alive" and interaction like this:

1. **Static Alive look** on the Button — layer **corner smoothing (~0.6 = superellipse)**,
   gradient fill, soft top sheen, lifted shadow.
2. **Interaction = State variants** — add a `State` property (Default / Hover / Pressed /
   Loading / Disabled). Draw each: **Hover lifts + firms the corner**, **Pressed settles +
   softens it**, Loading shows a spinner, Disabled fades. Drive the corner change with the
   corner **radius** — Smart Animate tweens radius, position, size, shadow, and colour, so
   the morph actually animates in the prototype; the superellipse smoothing % itself snaps,
   so radius is the animatable lever. This is how you "design the interaction," not just the
   resting look.
3. **Motion = a Smart Animate prototype** — wire `On hover → Hover` and
   `While pressing → Pressed` with **Smart Animate (~180ms, ease-out)**. That prototype IS
   the motion spec the code implements; you can preview the "breathing" in Figma's present mode.

A built reference lives on the Components page: the **`Button · States`** set (six states,
with Smart Animate hover/press reactions). Only after the states + prototype exist in Figma
do you implement them in `Button.vue`.

```text
Read:
- src/components/Button.vue
- src/design-system/tokens.ts
- docs/figma-mapping.md
- docs/research/xiaomi-alive-design-links.md
- docs/alive-button-preview.html  ← open this in a browser; its "After" button is the visual target

The current Button feels too rigid and generic.

The target look is the "After" button in docs/alive-button-preview.html: a vertical
brand gradient surface with a soft top-edge sheen highlight, a gentle lift on hover, and
a tactile press. Do not stop at a flat color with a hover shadow — that ticks the bullets
below but misses the "alive" character. Match the preview, then keep it calm enough for a
loan product.

The defining signature of Xiaomi's "Alive" identity (Kenya Hara) is the SUPERELLIPSE —
he chose n=3, between a square and a circle. `border-radius` alone only makes circular-arc
corners (what the preview approximates), NOT a superellipse. Use the modern CSS
`corner-shape: superellipse(2)` together with `border-radius` for a true squircle, and
consider animating the exponent on hover/press (e.g. `transition: corner-shape`) so the
shape gently breathes. It degrades to normal rounding where unsupported (Chromium 139+),
so it is safe progressive enhancement. In Figma, set the matching look with the layer's
corner smoothing (~0.6, the iOS squircle value), which is Figma's superellipse control.

Borrow the design thinking from Kenya Hara's Xiaomi "Alive" redesign:
- soft balance between square and circle
- superellipse-like geometry
- subtle life and responsiveness
- calm but tactile action feedback

Do not copy Xiaomi branding. Instead, redesign our Button component so the page visibly
feels more reassuring, interesting, and product-quality.

Design goals: Alive, Trustworthy, Tactile, Reassuring, Memorable.

Suggested interaction ideas:
- Use a softer `radius.button` token, closer to a superellipse feel.
- Add a subtle layered shadow so the primary button feels lifted but not flashy.
- Add a soft tonal shift on hover; a gentle press state (tiny scale/translate).
- Add a calm loading treatment (small spinner + stable text spacing).
- Respect `prefers-reduced-motion`.
- Keep transitions short, around 150-220ms.

Make the change visible on the loan calculator page; keep it a serious loan product, not
a game or marketing page. No decorative blobs, random gradients, or unrelated illustrations.

Implementation requirements:
- Keep the public Button API unchanged: variant, size, disabled, loading, slot content.
- Keep all variants: primary, secondary, danger, ghost.
- Preserve accessibility: visible focus, disabled behavior, loading with screen-reader text, no motion-only feedback.
- Use design tokens for color, spacing, radius, shadow, and typography.
- If a new visual value is needed, add it to src/design-system/tokens.ts first.
- Do not introduce external animation or UI libraries. Keep it beginner-friendly.

Figma requirements:
- Update the Figma Button component set to match the new Button design.
- Keep the component set named Button and preserve variant naming.
- Add or update a small Figma note:
  "Alive Button maps to src/components/Button.vue. Preserve variant, size, disabled, and loading props."

After editing:
- Run npm run build.
- Describe how to test the interaction in the browser.
- Explain what changed and why, and how it still follows docs/figma-mapping.md and CLAUDE.md.
```
