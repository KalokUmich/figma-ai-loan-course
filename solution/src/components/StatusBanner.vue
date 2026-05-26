<script setup lang="ts">
/** StatusBanner — maps to Figma `StatusBanner` (Tone variant set). */
withDefaults(
  defineProps<{
    tone?: 'info' | 'success' | 'warning' | 'error';
    title?: string;
    message?: string;
  }>(),
  { tone: 'info' },
);
</script>

<template>
  <div class="banner" :class="`banner--${tone}`" role="status">
    <span class="banner__dot" aria-hidden="true" />
    <div class="banner__text">
      <strong v-if="title" class="banner__title">{{ title }}</strong>
      <p v-if="message" class="banner__message">{{ message }}</p>
      <slot />
    </div>
  </div>
</template>

<style scoped>
.banner {
  display: flex;
  align-items: flex-start;
  gap: var(--spacing-md);
  padding: var(--spacing-lg);
  border-radius: var(--radius-md);
}
.banner--info {
  background: var(--color-info-subtle);
}
.banner--success {
  background: var(--color-success-subtle);
}
.banner--warning {
  background: var(--color-warning-subtle);
}
.banner--error {
  background: var(--color-danger-subtle);
}
.banner__dot {
  flex: none;
  width: 10px;
  height: 10px;
  margin-top: 5px;
  border-radius: 50%;
}
.banner--info .banner__dot {
  background: var(--color-info);
}
.banner--success .banner__dot {
  background: var(--color-success);
}
.banner--warning .banner__dot {
  background: var(--color-warning);
}
.banner--error .banner__dot {
  background: var(--color-danger);
}
.banner__text {
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.banner__title {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-text-primary);
}
.banner__message {
  margin: 0;
  font-size: 13px;
  line-height: 18px;
  color: var(--color-text-secondary);
}
</style>
