import { createRouter, createWebHistory } from 'vue-router';
import CalculatorPage from './pages/CalculatorPage.vue';
import LoanPurposePage from './pages/LoanPurposePage.vue';
import LoanReviewPage from './pages/LoanReviewPage.vue';

export const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'calculator', component: CalculatorPage },
    { path: '/loan-purpose', name: 'loan-purpose', component: LoanPurposePage },
    { path: '/loan-review', name: 'loan-review', component: LoanReviewPage },
  ],
});
