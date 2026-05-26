<script setup lang="ts">
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import Button from '../components/Button.vue';
import Card from '../components/Card.vue';
import Modal from '../components/Modal.vue';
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
const showConfirm = ref(false);
const submitting = ref(false);
const submitted = ref(false);

const goBack = () => router.push('/loan-purpose');

const confirmSubmit = () => {
  submitting.value = true;
  // Simulated submission so students can see Button loading + StatusBanner together.
  setTimeout(() => {
    submitting.value = false;
    submitted.value = true;
    showConfirm.value = false;
  }, 900);
};
</script>

<template>
  <main class="app-shell">
    <div class="column">
      <StatusBanner
        v-if="!submitted"
        tone="success"
        title="Pre-check complete"
        message="Your details look good. Review the estimate, then continue."
      />
      <StatusBanner
        v-else
        tone="success"
        title="Application submitted"
        message="A loan specialist will follow up with the next steps."
      />

      <header class="head">
        <h1>Review your loan estimate</h1>
      </header>

      <div class="cards">
        <Card title="Applicant &amp; loan details">
          <dl class="rows">
            <div class="row"><dt>Loan amount</dt><dd>{{ formatCurrency(loan.amount) }}</dd></div>
            <div class="row"><dt>Repayment term</dt><dd>{{ loan.months }} months</dd></div>
            <div class="row"><dt>Loan purpose</dt><dd>{{ loan.purpose || '—' }}</dd></div>
            <div class="row"><dt>Interest rate</dt><dd>{{ Math.round(ANNUAL_RATE * 100) }}% APR</dd></div>
          </dl>
        </Card>

        <Card title="Payment summary">
          <div class="tile">
            <span class="tile__label">Monthly payment</span>
            <strong class="tile__value">{{ formatCurrency(monthlyPayment) }}</strong>
          </div>
          <dl class="rows">
            <div class="row"><dt>Total repayable</dt><dd>{{ formatCurrency(totalRepayable) }}</dd></div>
            <div class="row"><dt>Total interest</dt><dd>{{ formatCurrency(totalInterest) }}</dd></div>
            <div class="row"><dt>Repayment cycle</dt><dd>Monthly × {{ loan.months }}</dd></div>
          </dl>
        </Card>
      </div>

      <Card title="AI workflow notes" variant="muted">
        <ul class="notes">
          <li>Every element here is an instance of a Figma component (StatusBanner, Card, Button).</li>
          <li>Claude Code read the Components page through Figma MCP and generated matching Vue components.</li>
          <li><code>docs/figma-mapping.md</code> is the Soft Code Connect contract that keeps Figma and code in sync.</li>
        </ul>
      </Card>

      <div class="actions">
        <Button variant="secondary" @click="goBack">Back</Button>
        <Button variant="primary" :disabled="submitted" @click="showConfirm = true">Continue</Button>
      </div>
    </div>

    <Modal
      :open="showConfirm"
      title="Submit application?"
      description="We'll run a soft check and send your estimate to a loan specialist."
      @close="showConfirm = false"
    >
      <template #footer>
        <Button variant="secondary" :disabled="submitting" @click="showConfirm = false">Cancel</Button>
        <Button variant="primary" :loading="submitting" @click="confirmSubmit">Confirm</Button>
      </template>
    </Modal>
  </main>
</template>

<style scoped>
.column {
  max-width: 960px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: var(--spacing-2xl);
}
.head h1 {
  margin: 0;
  font-size: 30px;
  line-height: 1.2;
  color: var(--color-text-primary);
}
.cards {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--spacing-2xl);
  align-items: start;
}
.rows {
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: var(--spacing-md);
}
.row {
  display: flex;
  justify-content: space-between;
  gap: var(--spacing-md);
}
.row dt {
  color: var(--color-text-secondary);
}
.row dd {
  margin: 0;
  font-weight: 500;
  color: var(--color-text-primary);
}
.tile {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-xs);
  padding: var(--spacing-lg);
  border-radius: var(--radius-md);
  background: var(--color-brand-subtle);
}
.tile__label {
  font-size: 13px;
  color: var(--color-text-secondary);
}
.tile__value {
  font-size: 28px;
  color: var(--color-brand);
}
.notes {
  margin: 0;
  padding-left: 18px;
  display: flex;
  flex-direction: column;
  gap: var(--spacing-xs);
  color: var(--color-text-secondary);
  font-size: 14px;
  line-height: 1.5;
}
.actions {
  display: flex;
  justify-content: space-between;
}
@media (max-width: 720px) {
  .cards {
    grid-template-columns: 1fr;
  }
}
</style>
