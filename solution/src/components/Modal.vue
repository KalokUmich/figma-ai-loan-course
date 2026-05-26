<script setup lang="ts">
/**
 * Modal — maps to Figma `Modal`. Confirmation / review overlay.
 * Provide actions through the `footer` slot (compose Button components there).
 */
import { onBeforeUnmount, watch } from 'vue';

const props = defineProps<{
  open: boolean;
  title?: string;
  description?: string;
}>();
const emit = defineEmits<{ close: [] }>();

function onKey(e: KeyboardEvent) {
  if (e.key === 'Escape') emit('close');
}

watch(
  () => props.open,
  (open) => {
    if (open) window.addEventListener('keydown', onKey);
    else window.removeEventListener('keydown', onKey);
  },
);
onBeforeUnmount(() => window.removeEventListener('keydown', onKey));
</script>

<template>
  <Teleport to="body">
    <div v-if="open" class="modal" @click.self="emit('close')">
      <div class="modal__dialog" role="dialog" aria-modal="true">
        <header class="modal__head">
          <h2 v-if="title" class="modal__title">{{ title }}</h2>
          <button class="modal__close" type="button" aria-label="Close" @click="emit('close')">
            ✕
          </button>
        </header>
        <p v-if="description" class="modal__desc">{{ description }}</p>
        <div class="modal__body"><slot /></div>
        <footer v-if="$slots.footer" class="modal__footer"><slot name="footer" /></footer>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.modal {
  position: fixed;
  inset: 0;
  display: grid;
  place-items: center;
  padding: var(--spacing-2xl);
  background: rgb(15 23 42 / 0.45);
  z-index: 50;
}
.modal__dialog {
  width: 100%;
  max-width: 440px;
  display: flex;
  flex-direction: column;
  gap: var(--spacing-lg);
  padding: var(--spacing-2xl);
  background: var(--color-bg-surface);
  border: 1px solid var(--color-border-default);
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-lg);
}
.modal__head {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
}
.modal__title {
  flex: 1;
  margin: 0;
  font-size: 18px;
  font-weight: 600;
  color: var(--color-text-primary);
}
.modal__close {
  border: 0;
  background: transparent;
  color: var(--color-text-secondary);
  font-size: 18px;
  cursor: pointer;
  line-height: 1;
}
.modal__desc {
  margin: 0;
  font-size: 14px;
  line-height: 20px;
  color: var(--color-text-secondary);
}
.modal__footer {
  display: flex;
  justify-content: flex-end;
  gap: var(--spacing-sm);
}
</style>
