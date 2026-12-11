# PesaPap Growth & Experimentation Capstone (Track B)

**Author:** Harith Parvez  
**Track:** Track B — Fintech & Mobile Money  
**Repository:** `plp-capstone-b-harith-parvez`

## Business Problem & Objectives
This capstone evaluates user growth, transaction volume, cohort retention, customer value segments, and onboarding experimentation for **PesaPap** across user and transaction records:

* **Data Integrity & Compliance:** Conduct a six-dimension data quality audit and logged cleaning pipeline while safeguarding user privacy under the **Kenya Data Protection Act** via salted SHA-256 pseudonymisation rather than storing raw phone numbers.
* **Exploratory Data Analysis & SQL:** Analyse univariate distributions, product and monthly transaction trends, cohort retention, and SQL queries using `JOIN`s, `GROUP BY ... HAVING`, and window functions.
* **Segmentation & Experimentation:** Build an eight-metric KPI scorecard, apply **RFM (Recency, Frequency, Monetary)** segmentation, and test onboarding conversion lift between Control (Group A) and Treatment (Group B) using a Chi-Square test and 95% confidence interval.
* **Stakeholder Reporting:** Deliver structured spreadsheet summaries, a multi-page visual report, and a 10-minute presentation slide deck alongside the executive summary.

## Repository Structure

```text
plp-capstone-b-harith-parvez/
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
├── reports/
│   ├── pesapap_stakeholder_summary.xlsx
│   ├── visual_report.pdf
│   ├── pesapap_capstone_presentation.pdf
│   ├── dashboard.png
│   └── [Executive Summary file]
├── data/
│   └── README.md
├── sql/
├── src/
├── requirements.txt
└── README.md