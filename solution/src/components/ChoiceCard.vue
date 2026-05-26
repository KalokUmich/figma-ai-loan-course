<script setup lang="ts">
/**
 * ChoiceCard — maps to Figma `ChoiceCard` (State=Default|Selected|Disabled).
 * Real radio semantics: renders a hidden <input type="radio"> so keyboard and
 * screen-reader selection work. Do not use Button to fake radio choices.
 */
import { computed, useId } from 'vue';

const props = withDefaults(
  defineProps<{
    modelValue?: string;
    name: string;
    value: string;
    label: string;
    description?: string;
    disabled?: boolean;
  }>(),
  { disabled: false },
);
defineEmits<{ 'update:modelValue': [value: string] }>();

const uid = useId();
const selected = computed(() => props.modelValue === props.value);
</script>

<template>
  <label
    class="choice"
    :class="{ 'choice--selected': selected, 'choice--disabled': disabled }"
    :for="uid"
  >
    <input
      :id="uid"
      class="choice__input"
      type="radio"
      :name="name"
      :value="value"
      :checked="selected"
      :disabled="disabled"
      @change="$emit('update:modelValue', value)"
    />
    <span class="choice__radio" aria-hidden="true">
      <span v-if="selected" class="choice__dot" />
    </span>
    <span class="choice__text">
      <span class="choice__label">{{ label }}</span>
      <span v-if="description" class="choice__desc">{{ description }}</span>
    </span>
  </label>
</template>

<style scoped>
.choice {
  display: flex;
  align-items: flex-start;
  gap: var(--spacing-md);
  padding: var(--spacing-lg);
  border: 1px solid var(--color-border-default);
  border-radius: var(--radius-lg);
  background: var(--color-bg-surface);
  cursor: pointer;
  transition: border-color 0.15s ease, background-color 0.15s ease;
}
.choice:hover:not(.choice--disabled) {
  border-color: var(--color-border-strong);
}
.choice--selected {
  border: 2px solid var(--color-brand);
  background: var(--color-brand-subtle);
  padding: calc(var(--spacing-lg) - 1px);
}
.choice--disabled {
  background: var(--color-bg-muted);
  opacity: 0.6;
  cursor: not-allowed;
}
.choice__input {
  position: absolute;
  opacity: 0;
  width: 1px;
  height: 1px;
}
.choice__radio {
  flex: none;
  width: 20px;
  height: 20px;
  margin-top: 1px;
  display: grid;
  place-items: center;
  border: 2px solid var(--color-border-default);
  border-radius: 50%;
}
.choice--selected .choice__radio {
  border-color: var(--color-brand);
}
.choice__dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--color-brand);
}
.choice__input:focus-visible + .choice__radio {
  outline: 2px solid var(--color-brand);
  outline-offset: 2px;
}
.choice__text {
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.choice__label {
  font-size: 15px;
  font-weight: 500;
  color: var(--color-text-primary);
}
.choice__desc {
  font-size: 13px;
  line-height: 18px;
  color: var(--color-text-secondary);
}
</style>
