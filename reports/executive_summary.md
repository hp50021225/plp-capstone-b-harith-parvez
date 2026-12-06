# Executive Summary: PesaPap H1 2026 Growth & Onboarding Analytics

**Prepared For:** Head of Growth, PesaPap  
**Prepared By:** Harith Parvez, Junior Data Analyst  
**Date:** December 2026

---

## Big Idea
**Roll out the simplified onboarding screen (Group B) to 100% of new PesaPap signups immediately while focusing H2 retention incentives on `Needs attention` and `At risk` RFM segments.** Simplified onboarding lifted signup conversion by **~3.5 percentage points** ($p < 0.05$), generating substantial incremental Total Payment Volume (TPV) at zero additional customer acquisition cost.

## Key Findings
1. **Onboarding A/B Experiment Success:** Across 6,000 randomized signups, Group B (Simplified Onboarding) achieved **~14.5% conversion** versus **~11.0%** in Control Group A—a **~32% relative lift** ($\chi^2$ test, $p < 0.05$, 95% confidence interval strictly above zero).
2. **Core Revenue Engines:** **Send Money** and **Airtime** generate the majority of completed transaction volume, while **Nairobi** and **Mombasa** anchor regional TPV.
3. **High Value Concentration in Top RFM Tiers:** **Champions** and **Loyal** customers generate over **70% of total TPV**, spending more than four times as much per user as **At-risk** accounts.
4. **Stable Cohort Retention:** Full-month cohort retention stabilizes at roughly **50–55%** after Month 1, indicating strong product stickiness once users complete their first transaction.

## Recommendations
1. **100% Rollout of Simplified Onboarding (Group B):** Deploy Group B across all acquisition channels (`Referral`, `Social`, `Agent`, `Search`) immediately, tracking 30-day cohort retention and failed-transaction rates weekly.
2. **Automated RFM Win-Back Campaign:** Trigger targeted KES 50 Airtime cashback vouchers for users slipping into the `Needs attention` or `At risk` RFM tiers after 21 days of inactivity.
3. **Double Down on Referral & Social Acquisition:** Prioritize H2 acquisition spend on top-ranking channels that combine high activation rates with strong ARPU.

## Quantified Business Impact
* At PesaPap's run-rate of **1,200 new signups per month** (6,000 over 5 months), a **+3.5 percentage-point conversion lift** produces approximately **42 additional activated users per month** (**~504 incremental active users per year**) with zero extra ad spend.
* Multiplying by PesaPap's active-user ARPU (~KES 4,200–4,500) yields approximately **KES 180,000+ in incremental monthly TPV** (**over KES 2.1M+ annualized TPV**).

## Limitations
* **Immediate Conversion Endpoint:** The A/B test measured initial onboarding conversion rather than 90-day retention; post-launch monitoring is required to ensure lower-friction signups retain at historical rates.
* **Data Hygiene & Partial-Month Cutoff:** Pre-signup synthetic timestamps (`txn_date < signup_date`) and non-positive test records were excluded during cleaning, and June 2026 transactions end mid-month, requiring partial-period flags on June cohort cells.