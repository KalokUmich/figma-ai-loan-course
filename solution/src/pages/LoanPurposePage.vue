<script setup lang="ts">
import { useRouter } from 'vue-router';
import Button from '../components/Button.vue';
import Card from '../components/Card.vue';
import ChoiceCard from '../components/ChoiceCard.vue';
import StatusBanner from '../components/StatusBanner.vue';
import { loan } from '../state/loanStore';

const router = useRouter();

const choices = [
  { value: 'Debt Consolidation', description: 'Combine balances into one payment' },
  { value: 'One Time Purchase', description: 'A single planned purchase' },
  { value: 'Student Loan', description: 'Tuition and study costs' },
  { value: 'Car', description: 'Vehicle purchase or refinance' },
  { value: 'House', description: 'Home improvement or deposit' },
  { value: 'Other', description: 'Something else' },
];

const goBack = () => router.push('/');
const goNext = () => {
  if (!loan.purpose) return;
  router.push('/loan-review');
};
</script>

<template>
  <main class="app-shell">
    <div class="column">
      <StatusBanner
        tone="info"
        title="Step 2 of 3"
        message="Choose how you'll use the loan. You can change this later."
      />
      <header class="head">
        <h1>Choose a loan purpose</h1>
        <p>Pick the option that best matches what you'll use the loan for.</p>
      </header>

      <Card title="Loan purpose">
        <div class="choices">
          <ChoiceCard
            v-for="c in choices"
            :key="c.value"
            v-model="loan.purpose"
            name="loan-purpose"
            :value="c.value"
            :label="c.value"
            :description="c.description"
          />
        </div>
      </Card>

      <p class="caption">Continue activates once a purpose is selected.</p>

      <div class="actions">
        <Button variant="secondary" @click="goBack">Back</Button>
        <Button variant="primary" :disabled="!loan.purpose" @click="goNext">Continue</Button>
      </div>
    </div>
  </main>
</template>

<style scoped>
.column {
  max-width: 760px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: var(--spacing-2xl);
}
.head h1 {
  margin: 0 0 var(--spacing-sm);
  font-size: 30px;
  line-height: 1.2;
  color: var(--color-text-primary);
}
.head p {
  margin: 0;
  font-size: 15px;
  color: var(--color-text-secondary);
}
.choices {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--spacing-lg);
}
.caption {
  margin: 0;
  font-size: 13px;
  color: var(--color-text-secondary);
}
.actions {
  display: flex;
  justify-content: space-between;
}
@media (max-width: 720px) {
  .choices {
    grid-template-columns: 1fr;
  }
}
</style>
