<script setup lang="ts">
/** Card — maps to Figma `Card` (Variant=Default|Muted). Grouped content. */
withDefaults(
  defineProps<{
    title?: string;
    description?: string;
    variant?: 'default' | 'muted';
  }>(),
  { variant: 'default' },
);
</script>

<template>
  <section class="card" :class="`card--${variant}`">
    <header v-if="title || description" class="card__head">
      <h3 v-if="title" class="card__title">{{ title }}</h3>
      <p v-if="description" class="card__desc">{{ description }}</p>
    </header>
    <slot />
  </section>
</template>

<style scoped>
.card {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-lg);
  padding: var(--spacing-2xl);
  border-radius: var(--radius-lg);
}
.card--default {
  background: var(--color-bg-surface);
  border: 1px solid var(--color-border-default);
}
.card--muted {
  background: var(--color-bg-muted);
  border: 1px solid transparent;
}
.card__head {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-xs);
}
.card__title {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: var(--color-text-primary);
}
.card__desc {
  margin: 0;
  font-size: 13px;
  line-height: 18px;
  color: var(--color-text-secondary);
}
</style>
