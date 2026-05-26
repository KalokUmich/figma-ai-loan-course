import { computed, reactive } from 'vue';

/**
 * Shared loan state across the multi-screen flow (Calculator → Loan Purpose →
 * Loan Review). A tiny reactive module keeps the beginner path dependency-free
 * while letting every screen read the same numbers.
 */
export const ANNUAL_RATE = 0.2;
const monthlyRate = ANNUAL_RATE / 12;

export const loan = reactive({
  amount: 8000,
  months: 24,
  hasCalculated: false,
  purpose: '',
});

export const monthlyPayment = computed(() => {
  const principal = loan.amount;
  const totalMonths = loan.months;
  if (principal <= 0 || totalMonths <= 0) return 0;
  const factor = Math.pow(1 + monthlyRate, totalMonths);
  return Math.round((principal * monthlyRate * factor) / (factor - 1));
});

export const totalRepayable = computed(() => monthlyPayment.value * loan.months);
export const totalInterest = computed(() => totalRepayable.value - loan.amount);

export const formatCurrency = (value: number) =>
  new Intl.NumberFormat('en-GB', {
    style: 'currency',
    currency: 'GBP',
    maximumFractionDigits: 0,
  }).format(value);
