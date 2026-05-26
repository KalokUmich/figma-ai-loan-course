<script setup lang="ts">
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import Button from '../components/Button.vue';
import Card from '../components/Card.vue';
import StatusBanner from '../components/StatusBanner.vue';
import {
  ANNUAL_RATE,
  formatCurrency,
  loan,
  monthlyPayment,
  totalInterest,
  totalRepayable,
} from '../state/loanStore';

const router = useRouter();
const calculating = ref(false);

const calculateLoan = () => {
  // Brief calm loading, then reveal — pairs Button loading with a success banner.
  calculating.value = true;
  setTimeout(() => {
    calculating.value = false;
    loan.hasCalculated = true;
  }, 700);
};

const continueToNextStep = () => {
  if (!loan.hasCalculated) return;
  router.push('/loan-purpose');
};
</script>

<template>
  <main class="app-shell">
    <section class="hero">
      <p class="eyebrow">Step 1 of 3</p>
      <h1>Simple loan product</h1>
      <p class="hero__intro">
        Choose an amount and repayment term, then calculate the repayment details. Every
        button, card, and status message on this page maps to a Figma component.
      </p>
    </section>

    <section class="layout">
      <Card title="Estimate a short-term loan" description="Drag to set your amount and term.">
        <label class="field">
          <span class="field__label">Loan amount</span>
          <input v-model.number="loan.amount" type="range" min="2000" max="20000" step="500" />
          <strong class="field__value">{{ formatCurrency(loan.amount) }}</strong>
        </label>

        <label class="field">
          <span class="field__label">Repayment time</span>
          <input v-model.number="loan.months" type="range" min="12" max="60" step="6" />
          <strong class="field__value">{{ loan.months }} months</strong>
        </label>

        <StatusBanner
          tone="info"
          title="Default rate: 20% APR"
          :message="`Interest is fixed at ${Math.round(ANNUAL_RATE * 100)}% APR for this demo product.`"
        />

        <Button variant="primary" size="lg" :loading="calculating" @click="calculateLoan">
          Confirm calculation
        </Button>
      </Card>

      <Card title="Your estimate" variant="muted">
        <div v-if="loan.hasCalculated" class="results">
          <StatusBanner
            tone="success"
            title="Calculation ready"
            message="Your repayment estimate has been prepared."
          />
          <div class="result-row">
            <span>Monthly payment</span>
            <strong>{{ formatCurrency(monthlyPayment) }}</strong>
          </div>
          <div class="result-row">
            <span>Total repayable</span>
            <strong>{{ formatCurrency(totalRepayable) }}</strong>
          </div>
          <div class="result-row">
            <span>Total interest</span>
            <strong>{{ formatCurrency(totalInterest) }}</strong>
          </div>
          <div class="result-row">
            <span>Repayment cycle</span>
            <strong>Monthly for {{ loan.months }} months</strong>
          </div>

          <Button variant="primary" size="lg" @click="continueToNextStep">Continue</Button>
        </div>

        <StatusBanner
          v-else
          tone="info"
          title="No calculation yet"
          message="Press Confirm calculation to reveal the repayment cycle and loan details."
        />
      </Card>
    </section>
  </main>
</template>

<style scoped>
.hero {
  max-width: 720px;
  margin-bottom: var(--spacing-3xl);
}
.hero h1 {
  margin: 0 0 var(--spacing-lg);
  font-size: 40px;
  line-height: 1.1;
  color: var(--color-text-primary);
}
.hero__intro {
  margin: 0;
  font-size: 16px;
  line-height: 1.6;
  color: var(--color-text-secondary);
}
.layout {
  display: grid;
  grid-template-columns: 1.2fr 0.8fr;
  gap: var(--spacing-2xl);
  align-items: start;
}
.field {
  display: grid;
  gap: var(--spacing-sm);
}
.field__label {
  font-size: 14px;
  font-weight: 500;
  color: var(--color-text-strong);
}
.field input[type='range'] {
  width: 100%;
  accent-color: var(--color-brand);
}
.field__value {
  font-size: 20px;
  color: var(--color-text-primary);
}
.results {
  display: grid;
  gap: var(--spacing-lg);
}
.result-row {
  display: flex;
  justify-content: space-between;
  gap: var(--spacing-lg);
  padding-bottom: var(--spacing-md);
  border-bottom: 1px solid var(--color-border-default);
}
.result-row span {
  color: var(--color-text-secondary);
}
.result-row strong {
  color: var(--color-text-primary);
}
@media (max-width: 760px) {
  .layout {
    grid-template-columns: 1fr;
  }
  .hero h1 {
    font-size: 32px;
  }
}
</style>
