# Dataset Documentation, Ethics & Privacy Statement

## 1. Data Source, Licence & Access Details
* **Dataset Name:** PesaPap Extended Fintech & Mobile Money Dataset (`generate_data.py`, deterministic seed `2026`).
* **Source & Attribution:** Synthetic fintech ledger modeled on PLP Data Analytics Week 5 PesaPap schema, scaled to 6,000 users and 25,000 transactions for Capstone Track B.
* **Licence:** MIT / Educational Open Use (reproducible via `python data/generate_data.py`).
* **Date Accessed / Generated:** December 2026.

## 2. Table Grain & Schema
1. **`users.csv` (6,000 clean rows):** Grain = **1 row per registered user** (`user_id` PK). Fields: `user_id`, `phone_hash`, `signup_date`, `county`, `acquisition_channel`, `kyc_tier`.
2. **`transactions.csv` (~22,000+ clean rows):** Grain = **1 row per mobile-money transaction** (`txn_id` PK, `user_id` FK). Fields: `txn_id`, `user_id`, `txn_date`, `product`, `amount`, `status`.
3. **`experiment.csv` (6,000 clean rows):** Grain = **1 row per user in the onboarding A/B test** (`user_id` PK/FK). Fields: `user_id`, `exp_group` (`A` = Control, `B` = Simplified Onboarding), `converted` (`0`/`1`).

## 3. Ethics & Privacy Statement (Section 3.23 & Kenya Data Protection Act Compliance)
* **Personal / Sensitive Fields Identified:** Mobile phone numbers (`MSISDN`), national ID numbers, full legal names, and exact GPS coordinates constitute Personally Identifiable Information (PII) under the Kenya Data Protection Act (2019).
* **De-Identification & Pseudonymisation Applied:**
  * Full names, national IDs, and precise home addresses were **never collected or stored**.
  * Raw Kenyan phone numbers (`+2547XXXXXXXX`) were **pseudonymised at ingestion** using a salted SHA-256 cryptographic hash (`phone_hash`), preventing reverse-lookup of any customer's mobile number while preserving unique user linkage.
* **Aggregation Guarantee in Published Outputs:** All SQL outputs, Excel summaries, dashboards, and slide visuals report only **county-level, channel-level, or cohort-level aggregates** (minimum cell size $\ge 30$ users), ensuring no individual customer can ever be re-identified.