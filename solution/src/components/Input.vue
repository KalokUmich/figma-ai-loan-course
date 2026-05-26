<script setup lang="ts">
/** Input — maps to Figma `Input` (State=Default|Error). Labelled field with helper. */
import { useId } from 'vue';

withDefaults(
  defineProps<{
    modelValue?: string | number;
    label?: string;
    type?: string;
    placeholder?: string;
    helper?: string;
    tone?: 'default' | 'error';
    disabled?: boolean;
  }>(),
  { type: 'text', tone: 'default', disabled: false },
);
defineEmits<{ 'update:modelValue': [value: string] }>();

const uid = useId();
</script>

<template>
  <div class="input" :class="`input--${tone}`">
    <label v-if="label" :for="uid" class="input__label">{{ label }}</label>
    <input
      :id="uid"
      class="input__field"
      :type="type"
      :value="modelValue"
      :placeholder="placeholder"
      :disabled="disabled"
      :aria-invalid="tone === 'error' || undefined"
      @input="$emit('update:modelValue', ($event.target as HTMLInputElement).value)"
    />
    <p v-if="helper" class="input__helper">{{ helper }}</p>
  </div>
</template>

<style scoped>
.input {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-sm);
}
.input__label {
  font-size: 14px;
  font-weight: 500;
  color: var(--color-text-strong);
}
.input__field {
  height: 40px;
  padding: 0 var(--spacing-md);
  border: 1px solid var(--color-border-default);
  border-radius: var(--radius-md);
  background: var(--color-bg-surface);
  color: var(--color-text-primary);
}
.input__field::placeholder {
  color: var(--color-text-secondary);
}
.input__field:focus-visible {
  outline: 2px solid var(--color-brand);
  outline-offset: 1px;
  border-color: var(--color-brand);
}
.input--error .input__field {
  border-color: var(--color-danger);
}
.input--error .input__field:focus-visible {
  outline-color: var(--color-danger);
  border-color: var(--color-danger);
}
.input__helper {
  margin: 0;
  font-size: 13px;
  line-height: 18px;
  color: var(--color-text-secondary);
}
.input--error .input__helper {
  color: var(--color-danger);
}
.input__field:disabled {
  background: var(--color-bg-muted);
  cursor: not-allowed;
}
</style>
