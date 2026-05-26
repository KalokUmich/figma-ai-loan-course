<script setup lang="ts">
import { computed, ref } from 'vue';

const amount = ref(8000);
const months = ref(24);
const annualRate = 0.2;
const hasCalculated = ref(false);
const isReadyForNextStep = ref(false);

const monthlyRate = annualRate / 12;

const monthlyPayment = computed(() => {
  const principal = amount.value;
  const totalMonths = months.value;

  if (principal <= 0 || totalMonths <= 0) {
    return 0;
  }

  const factor = Math.pow(1 + monthlyRate, totalMonths);
  return Math.round((principal * monthlyRate * factor) / (factor - 1));
});

const totalRepayable = computed(() => monthlyPayment.value * months.value);
const totalInterest = computed(() => totalRepayable.value - amount.value);

const formatCurrency = (value: number) =>
  new Intl.NumberFormat('en-GB', {
    style: 'currency',
    currency: 'GBP',
    maximumFractionDigits: 0,
  }).format(value);

const calculateLoan = () => {
  hasCalculated.value = true;
  isReadyForNextStep.value = false;
};

const continueToNextStep = () => {
  if (!hasCalculated.value) {
    return;
  }

  isReadyForNextStep.value = true;
};
</script>

<template>
  <main class="app-shell">
    <section class="hero-panel">
      <p class="eyebrow">Starting point</p>
      <h1>Simple loan product</h1>
      <p class="intro">
        This first version intentionally avoids reusable components and Figma mapping.
        It works, but every button, card, and status area owns its own styling.
      </p>
    </section>

    <section class="calculator-layout">
      <div class="loan-form-card">
        <div class="section-heading">
          <p class="section-kicker">Loan calculator</p>
          <h2>Estimate a short-term loan</h2>
          <p>Choose an amount and repayment term, then calculate the repayment details.</p>
        </div>

        <label class="field">
          <span>Loan amount</span>
          <input v-model.number="amount" type="range" min="2000" max="20000" step="500" />
          <strong>{{ formatCurrency(amount) }}</strong>
        </label>

        <label class="field">
          <span>Repayment time</span>
          <input v-model.number="months" type="range" min="12" max="60" step="6" />
          <strong>{{ months }} months</strong>
        </label>

        <div class="notice-box">
          <strong>Default rate: 20% APR</strong>
          <span>This notice is styled directly in the page, not through a StatusBanner component.</span>
        </div>

        <button class="calculate-button" @click="calculateLoan">Confirm calculation</button>
      </div>

      <aside class="summary-card">
        <div class="section-heading">
          <p class="section-kicker">Payment details</p>
          <h2>Your estimate</h2>
        </div>

        <div v-if="hasCalculated" class="results">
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
            <strong>Monthly for {{ months }} months</strong>
          </div>

          <button class="continue-button" @click="continueToNextStep">Continue</button>

          <div v-if="isReadyForNextStep" class="next-step-note">
            <strong>Next teaching moment</strong>
            <span>
              In the componentized version, this Continue action will navigate to the Loan Purpose page.
            </span>
          </div>
        </div>

        <div v-else class="empty-state">
          <strong>No calculation yet</strong>
          <p>Press confirm to reveal the repayment cycle and loan details.</p>
        </div>
      </aside>
    </section>
  </main>
</template>
