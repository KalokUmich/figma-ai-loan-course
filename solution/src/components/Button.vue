<script setup lang="ts">
/**
 * Button — maps to Figma `Button` (Variant × Size variant set).
 * See docs/figma-mapping.md. Public API (unchanged across the Alive redesign):
 * variant, size, disabled, loading.
 *
 * Alive redesign (course step 11): the real signature of Xiaomi's "Alive" identity
 * is the SUPERELLIPSE (Kenya Hara, n=3, between square and circle). We use
 * `corner-shape: superellipse()` so the corners are a true squircle, not circular-arc
 * rounding, and animate the exponent on hover/press so the shape gently breathes.
 * The top sheen and tonal gradient are baked into a single layered background (no
 * stacked overlay element), so the corners stay one clean superellipse outline.
 * Falls back to border-radius rounding where corner-shape is unsupported.
 */
withDefaults(
  defineProps<{
    variant?: 'primary' | 'secondary' | 'ghost' | 'danger';
    size?: 'sm' | 'md' | 'lg';
    disabled?: boolean;
    loading?: boolean;
    type?: 'button' | 'submit' | 'reset';
  }>(),
  { variant: 'primary', size: 'md', disabled: false, loading: false, type: 'button' },
);
</script>

<template>
  <button
    :type="type"
    class="btn"
    :class="[`btn--${variant}`, `btn--${size}`, { 'btn--loading': loading }]"
    :disabled="disabled || loading"
    :aria-busy="loading || undefined"
  >
    <span v-if="loading" class="btn__spinner" aria-hidden="true" />
    <span class="btn__label"><slot /></span>
    <span v-if="loading" class="btn__sr">Loading</span>
  </button>
</template>

<style scoped>
.btn {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--spacing-sm);
  border: 1px solid transparent;
  /* True superellipse — the defining Xiaomi "Alive" geometry.
     Falls back to circular-arc rounding where corner-shape is unsupported. */
  border-radius: var(--radius-button);
  corner-shape: superellipse(2);
  font-weight: 600;
  cursor: pointer;
  transition:
    transform 0.18s ease,
    box-shadow 0.18s ease,
    background-color 0.16s ease,
    border-color 0.16s ease,
    corner-shape 0.2s ease;
}

/* sizes */
.btn--sm {
  height: 32px;
  padding: 0 var(--spacing-md);
  font-size: 13px;
}
.btn--md {
  height: 40px;
  padding: 0 var(--spacing-lg);
  font-size: 14px;
}
.btn--lg {
  height: 48px;
  padding: 0 var(--spacing-xl);
  font-size: 16px;
}

/* Alive surfaces: a faint top sheen + a gentle tonal gradient, both baked into the
   element's own background so the superellipse outline stays a single clean edge. */
.btn--primary {
  background:
    linear-gradient(180deg, rgb(255 255 255 / 0.1) 0%, rgb(255 255 255 / 0) 52%),
    linear-gradient(180deg, color-mix(in srgb, var(--color-brand) 92%, white) 0%, var(--color-brand) 100%);
  color: var(--color-text-on-brand);
  box-shadow: var(--shadow-button);
}
.btn--danger {
  background:
    linear-gradient(180deg, rgb(255 255 255 / 0.1) 0%, rgb(255 255 255 / 0) 52%),
    linear-gradient(180deg, color-mix(in srgb, var(--color-danger) 92%, white) 0%, var(--color-danger) 100%);
  color: var(--color-text-on-brand);
  box-shadow: var(--shadow-button);
}
.btn--secondary {
  background: var(--color-bg-surface);
  border-color: var(--color-border-strong);
  color: var(--color-text-primary);
}
.btn--secondary:hover:not(:disabled) {
  background: var(--color-bg-muted);
}
.btn--ghost {
  background: transparent;
  color: var(--color-text-strong);
}
.btn--ghost:hover:not(:disabled) {
  background: var(--color-bg-muted);
}

/* Alive interaction (matches the Figma prototype):
   HOVER = lifts + firms the corner.  PRESS = settles + softens the corner.
   The corner change rides on border-radius (which Smart Animate tweens in Figma);
   corner-shape adds the precise superellipse morph that only CSS can animate. */
.btn:hover:not(:disabled) {
  corner-shape: superellipse(2.7);
  border-radius: 16px;
}
.btn--primary:hover:not(:disabled),
.btn--danger:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: var(--shadow-button-hover);
}
.btn:active:not(:disabled) {
  corner-shape: superellipse(1.5);
  border-radius: 22px;
  transform: translateY(1px) scaleY(0.97);
}
.btn--primary:active:not(:disabled),
.btn--danger:active:not(:disabled) {
  box-shadow: var(--shadow-button);
}

.btn:focus-visible {
  outline: 3px solid rgb(13 148 136 / 0.35);
  outline-offset: 3px;
}

.btn:disabled {
  opacity: 0.55;
  cursor: not-allowed;
  box-shadow: none;
}

/* calm loading — label stays in place */
.btn--loading {
  cursor: progress;
}
.btn__spinner {
  width: 14px;
  height: 14px;
  border: 2px solid currentColor;
  border-right-color: transparent;
  border-radius: 50%;
  animation: btn-spin 0.7s linear infinite;
}
.btn__sr {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip: rect(0 0 0 0);
  white-space: nowrap;
}

@keyframes btn-spin {
  to {
    transform: rotate(360deg);
  }
}

@media (prefers-reduced-motion: reduce) {
  .btn {
    transition: background-color 0.16s ease, border-color 0.16s ease;
  }
  .btn:hover:not(:disabled),
  .btn:active:not(:disabled) {
    transform: none;
    corner-shape: superellipse(2);
  }
  .btn__spinner {
    animation: none;
  }
}
</style>
