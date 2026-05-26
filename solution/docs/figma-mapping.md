# Figma Mapping

## Purpose

This file is the mapping contract between Figma design components and Vue code
components. When a Figma component appears in a design, this document explains which Vue
component implements it.

## Soft Code Connect Role

Official Figma Code Connect may not be available in this learning environment (it
requires a supported Figma plan and Developer seat). This document acts as the project's
**Soft Code Connect** source of truth. Claude Code and the Figma MCP workflow use this
file to translate Figma components into Vue components when official Code Connect
metadata is unavailable.

Figma file: https://www.figma.com/design/GDhvUGEFa6kIuPrsMqp3io

## Foundations → Tokens

Two Figma variable collections drive everything. `Primitives` holds raw values; the
`Color` collection holds semantic tokens that **alias** a primitive (change a primitive
once and every semantic token follows). The same values are exposed as CSS custom
properties in `src/styles/main.css` and as the typed mirror in `src/design-system/tokens.ts`.

| Figma | Code |
| --- | --- |
| `Primitives` collection (color/spacing/radius) | raw values in `tokens.primitives`, `tokens.space`, `tokens.radius` |
| `Color` semantic collection (aliased) | `tokens.color.*` |
| Text styles (Inter ramp) | `tokens.font.style.*` |
| WEB code syntax `var(--token)` | CSS custom properties in `src/styles/main.css` |

### Color primitives

| Token | Value | | Token | Value |
| --- | --- | --- | --- | --- |
| `color/white` | `#FFFFFF` | | `color/gray/300` | `#CBD5E1` |
| `color/teal/50` | `#ECF6F4` | | `color/gray/500` | `#64748B` |
| `color/teal/500` | `#2B8C82` | | `color/gray/700` | `#334155` |
| `color/teal/600` | `#0F6E66` | | `color/gray/900` | `#0F172A` |
| `color/teal/700` | `#0B564F` | | `color/red/50` | `#FEF2F2` |
| `color/gray/50` | `#F8FAFC` | | `color/red/500` | `#EF4444` |
| `color/gray/100` | `#F1F5F9` | | `color/red/600` | `#DC2626` |
| `color/gray/200` | `#E2E8F0` | | `color/green/50` | `#F0FDF4` |
| `color/green/600` | `#2F8A5B` | | `color/amber/50` | `#FFFBEB` |
| `color/amber/500` | `#CC8B2E` | | `color/blue/50` | `#EFF6FF` |
| `color/blue/600` | `#3E6BB8` | | | |

### Semantic color (aliases primitives)

| Semantic token | → Primitive | Value | Used for |
| --- | --- | --- | --- |
| `color/brand` | `teal/600` | `#0F6E66` | primary action, accents, links |
| `color/brand-hover` | `teal/700` | `#0B564F` | primary hover |
| `color/brand-bright` | `teal/500` | `#2B8C82` | Alive gradient top stop |
| `color/brand-subtle` | `teal/50` | `#ECF6F4` | selected ChoiceCard, summary tile |
| `color/bg/surface` | `white` | `#FFFFFF` | cards, fields |
| `color/bg/muted` | `gray/50` | `#F8FAFC` | page background |
| `color/bg/canvas` | `gray/100` | `#F1F5F9` | slot/placeholder fills |
| `color/text/primary` | `gray/900` | `#0F172A` | headings, values |
| `color/text/secondary` | `gray/500` | `#64748B` | helper text |
| `color/text/strong` | `gray/700` | `#334155` | labels, ghost button |
| `color/text/on-brand` | `white` | `#FFFFFF` | text on brand/danger fills |
| `color/border/default` | `gray/200` | `#E2E8F0` | card / field borders |
| `color/border/strong` | `gray/300` | `#CBD5E1` | secondary button border |
| `color/info` | `blue/600` | `#3E6BB8` | StatusBanner info, step banners |
| `color/success` | `green/600` | `#2F8A5B` | StatusBanner success |
| `color/warning` | `amber/500` | `#CC8B2E` | StatusBanner warning |
| `color/danger` | `red/600` | `#DC2626` | errors, danger button — kept vivid for signal |
| `*-subtle` | `*/50` | — | matching tinted StatusBanner backgrounds |

### Spacing & radius

| Token | px | | Token | px |
| --- | --- | --- | --- | --- |
| `spacing/xs` | 4 | | `radius/sm` | 6 |
| `spacing/sm` | 8 | | `radius/md` | 8 |
| `spacing/md` | 12 | | `radius/lg` | 12 |
| `spacing/lg` | 16 | | `radius/xl` | 16 |
| `spacing/xl` | 20 | | `radius/button` | 18 |
| `spacing/2xl` | 24 | | `radius/pill` | 999 |
| `spacing/3xl`…`5xl` | 32 / 40 / 48 | | | |

### Typography (Inter text styles)

| Style | Size / line-height | Weight |
| --- | --- | --- |
| `Heading/XL` | 28 / 34 | Semi Bold |
| `Heading/L` | 22 / 28 | Semi Bold |
| `Heading/M` | 18 / 24 | Semi Bold |
| `Title/S` | 16 / 22 | Semi Bold |
| `Body/M` | 15 / 22 | Regular |
| `Body/S` | 13 / 18 | Regular |
| `Label/M` | 14 / 20 | Medium |
| `Eyebrow` | 12 / 16 | Semi Bold |

### Palette rationale (restraint)

The palette is deliberately calm for a trustworthy loan product:

- **Brand teal is deep and low-chroma** (`#0F6E66`), not an electric mint — premium and
  quiet. Every brand surface aliases it, so the product reads cohesive.
- **Intent colors are muted** (info / success / warning) so they support rather than
  shout — except **`danger` stays vivid red** so an error or destructive action still
  reads instantly. Color is the one signal kept loud on purpose.
- **Neutral elevation:** `--shadow-button` is a soft neutral shadow (no colored glow);
  the primary Button uses a very subtle tonal gradient plus a baked-in top sheen.
- **Superellipse corners:** the Alive Button pairs `border-radius: var(--radius-button)`
  with `corner-shape: superellipse()` — a true squircle (Xiaomi "Alive"), not a circular
  arc. In Figma the same look is set via layer corner smoothing (~0.6).

## Component Mapping Table

| Figma component | Vue component path | Usage | Notes |
| --- | --- | --- | --- |
| Button | `src/components/Button.vue` | Primary and secondary user actions | Variant × Size variant set. Do not recreate buttons with raw HTML or one-off classes. |
| Card | `src/components/Card.vue` | Grouped content, summaries, layout sections | Variants Default / Muted. Title + description props + default slot. |
| StatusBanner | `src/components/StatusBanner.vue` | Feedback, warnings, success, error, info | Tone variant set. Title + message + default slot. |
| Input | `src/components/Input.vue` | Labelled form fields | State Default / Error. v-model, label, helper, tone. |
| Modal | `src/components/Modal.vue` | Confirmation or review overlay | Open/close, title, description, default slot; composes Button instances. |
| ChoiceCard | `src/components/ChoiceCard.vue` | Single-select option cards / radio-style choices | State Default / Selected / Disabled. Do not use Button to fake radio choices. |

## Button

- Always use `src/components/Button.vue` when implementing a button from Figma.
- Do not use raw `<button>` in page files (except inside `Button.vue` itself).
- Preserve Figma intent through props: `variant`, `size`, `disabled`, `loading`.
- Use tokens for color, spacing, radius, and typography.

| Prop | Values | Purpose |
| --- | --- | --- |
| `variant` | `primary \| secondary \| ghost \| danger` | Visual priority and intent (maps to Figma `Variant`). |
| `size` | `sm \| md \| lg` | Height/padding/text size (maps to Figma `Size` = Small/Medium/Large). |
| `disabled` | `boolean` | Prevents interaction, shows disabled state. |
| `loading` | `boolean` | Shows progress; keeps label width stable; sets `aria-busy`. |

```text
Figma: Button / Variant=Primary, Size=Medium
```
```vue
<Button variant="primary" size="md">Confirm calculation</Button>
```

## Card

| Prop | Values | Purpose |
| --- | --- | --- |
| `title` | `string` | Optional heading. |
| `description` | `string` | Optional supporting text. |
| `variant` | `default \| muted` | Surface treatment (maps to Figma `Variant`). |
| default slot | — | Card body content. |

## StatusBanner

| Prop | Values | Purpose |
| --- | --- | --- |
| `tone` | `info \| success \| warning \| error` | Maps to Figma `Tone`. |
| `title` | `string` | Bold lead line. |
| `message` | `string` | Supporting text. |
| default slot | — | Optional richer body, used instead of `message`. |

## Input

| Prop | Values | Purpose |
| --- | --- | --- |
| `modelValue` | `string \| number` | `v-model` binding. |
| `label` | `string` | Field label. |
| `type` | `string` | Native input type. |
| `placeholder` | `string` | Placeholder text. |
| `helper` | `string` | Helper / validation text. |
| `tone` | `default \| error` | Maps to Figma `State`. |
| `disabled` | `boolean` | Disables the field. |

## Modal

| Prop / event | Values | Purpose |
| --- | --- | --- |
| `open` | `boolean` | Controls visibility. |
| `title` | `string` | Dialog title. |
| `description` | `string` | Supporting text. |
| default slot | — | Dialog body. |
| `@close` | event | Emitted on backdrop/close/escape. |

## ChoiceCard

- Always use `src/components/ChoiceCard.vue` for a Figma ChoiceCard or single-select
  option card. Do not use Button instances to represent radio choices.
- Preserve Figma intent through `name`, `value`, `label`, `description`, `disabled`, and
  `v-model`. Render a real `<input type="radio">` for accessibility.

| Prop | Values | Purpose |
| --- | --- | --- |
| `modelValue` | `string` | Selected value via `v-model`. |
| `name` | `string` | Groups radio choices. |
| `value` | `string` | Value emitted when selected. |
| `label` | `string` | Main visible label. |
| `description` | `string` | Optional helper text. |
| `disabled` | `boolean` | Prevents selection. |

```text
Figma: ChoiceCard / State=Selected, Label = Debt Consolidation
```
```vue
<ChoiceCard v-model="purpose" name="loan-purpose" value="Debt Consolidation" label="Debt Consolidation" />
```

## AI Instructions

- When reading Figma designs, identify component instances and convert them to the mapped
  Vue components. Never create duplicate implementations.
- If a Figma style does not match an existing prop, suggest extending the component
  (add the prop/variant) instead of hard-coding page-level styling.
- Keep the public component APIs stable across redesigns (e.g. the Alive Button keeps
  `variant`, `size`, `disabled`, `loading`).
