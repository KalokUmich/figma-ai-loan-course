# Figma Mapping

## Purpose

This file is the mapping contract between Figma design components and Vue code
components.

When a Figma component appears in a design, this document explains which Vue
component should be used to implement it.

## Soft Code Connect Role

Official Figma Code Connect may not be available in this learning environment
because it requires a supported Figma plan and Developer seat.

This document acts as the project's Soft Code Connect source of truth.

Codex and Figma MCP workflows should use this file to translate Figma components
into Vue components when official Code Connect metadata is unavailable.

## Component Mapping Table

| Figma component name | Vue component path | Usage | Notes |
| --- | --- | --- | --- |
| Button | `src/components/Button.vue` | Primary and secondary user actions | Do not recreate buttons using raw HTML or one-off classes. |
| ChoiceCard | `src/components/ChoiceCard.vue` | Single-select option cards and radio-style choices | Do not use Button to fake radio choices when ChoiceCard can express the interaction. |

## Button Rules

- Always use `src/components/Button.vue` when implementing a button from Figma.
- Do not use raw `<button>` directly in page files unless creating the Button component itself.
- Preserve Figma intent through props such as `variant`, `size`, `disabled`, and `loading`.
- Use design tokens for color, spacing, radius, and typography once tokens exist.
- Prefer component props over custom page-level styling.

## Expected Button Props

| Prop | Expected values | Purpose |
| --- | --- | --- |
| `variant` | `primary \| secondary \| danger \| ghost` | Controls visual priority and intent. |
| `size` | `sm \| md \| lg` | Controls height, padding, and text size. |
| `disabled` | `boolean` | Prevents interaction and shows disabled state. |
| `loading` | `boolean` | Shows that an action is in progress. |

## Button Example Mapping

Figma:

```text
Button / Primary / Medium
```

Vue:

```vue
<Button variant="primary" size="md">Confirm calculation</Button>
```

## ChoiceCard Rules

- Always use `src/components/ChoiceCard.vue` when implementing a Figma ChoiceCard or single-select option card.
- Do not use Button instances to represent radio choices when `ChoiceCard.vue` can express the design.
- Preserve Figma intent through props such as `name`, `value`, `label`, `description`, `disabled`, and `v-model`.
- Use ChoiceCard for loan purpose choices, plan choices, eligibility options, and similar single-select decisions.
- Prefer extending `ChoiceCard.vue` over writing one-off selectable card markup.

## Expected ChoiceCard Props

| Prop | Expected values | Purpose |
| --- | --- | --- |
| `modelValue` | `string` | Stores the selected value through `v-model`. |
| `name` | `string` | Groups radio choices together. |
| `value` | `string` | The value emitted when this choice is selected. |
| `label` | `string` | Main visible choice label. |
| `description` | `string` | Optional helper text. |
| `disabled` | `boolean` | Prevents selection. |

## ChoiceCard Example Mapping

Figma:

```text
ChoiceCard / Selected
Label = Debt Consolidation
```

Vue:

```vue
<ChoiceCard
  v-model="selectedPurpose"
  name="loan-purpose"
  value="Debt Consolidation"
  label="Debt Consolidation"
/>
```

## AI Instructions

- When reading Figma designs, identify Button instances.
- Convert Button instances into the Vue Button component.
- Do not create duplicate button implementations.
- If the Figma button style does not match an existing prop, suggest extending `Button.vue`.
- Identify Figma ChoiceCard instances.
- Convert ChoiceCard instances into the Vue ChoiceCard component.
- Do not duplicate radio/card choice markup in page files.
- If a Figma choice state is unsupported, suggest extending `ChoiceCard.vue`.
