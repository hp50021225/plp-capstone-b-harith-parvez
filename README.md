# PesaPap Fintech & Mobile Money Growth Analytics (Capstone Track B)

**Repository:** `plp-capstone-b-harith-parvez`  
**Author:** Harith Parvez | Mombasa, Kenya  
**Track:** Track B — Fintech and Mobile Money

## Business Problem
PesaPap, a Kenyan digital-payments start-up, scaled rapidly in H1 2026 but lacked a unified view of transaction drivers, customer retention, and the impact of its simplified onboarding A/B experiment. This capstone delivers a reproducible SQLite + Python analytics pipeline, executive visual report, Excel stakeholder summary, and presentation deck to guide H2 2026 growth allocation.

## Key Findings
* **Onboarding Experiment:** Simplified onboarding (Group B) lifted conversion from ~11.0% to ~14.5% (+3.5 percentage points, $p < 0.05$).
* **Revenue Drivers:** Send Money and Airtime lead product TPV; Nairobi and Mombasa lead regional volume.
* **Customer Value & Retention:** Champions and Loyal RFM segments drive >70% of TPV, while monthly cohort retention holds steady at ~50–55% across full months.

## Tools Used
* **Languages & Querying:** Python 3, SQL (SQLite)
* **Libraries:** `pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn`, `openpyxl`
* **BI & Reporting:** Looker Studio, Excel, Markdown, PDF

## Dashboard & Visual Report
* **Visual Report & Dashboard Preview:** See [`reports/visual_report.pdf`](reports/visual_report.pdf) and [`reports/dashboard.png`](reports/dashboard.png).
* **Interactive Looker Studio Dashboard:** [PesaPap H1 2026 Growth Dashboard](https://lookerstudio.google.com/) *(optional: connect `data/transactions.csv` in Looker Studio and paste your public share link here)*.

## Repository Structure
```text
plp-capstone-b-harith-parvez/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md
│   └── generate_data.py
├── src/
│   └── cleaning.py
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
├── sql/
│   └── queries.sql
└── reports/
    ├── executive_summary.md
    ├── visual_report.pdf
    ├── dashboard.png
    ├── slides.pdf
    └── stakeholder_summary.xlsx