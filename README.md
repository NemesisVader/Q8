
# Customer Retention Rate — 2024 Quarterly Analysis

**Verification Email:** 23f2004203@ds.study.iitm.ac.in

## Data
Source file: `data/retention_2024.csv`

| Quarter | RetentionRate |
|--------:|--------------:|
| Q1      | 72.95 |
| Q2      | 72.04 |
| Q3      | 69.65 |
| Q4      | 72.85 |

**Average (must be correct): `71.87`**

**Industry Target:** `85`

## How to run
```bash
python scripts/analyse_retention.py
```
Outputs are written to `figures/`:
- `trend.png` — Quarterly trend with industry target line
- `benchmark.png` — Bar chart with target and average lines

## Key Findings
- The 2024 average retention rate is **71.87**, well below the **industry target of 85**.
- Q3 dips to **69.65**, the lowest quarter, pulling down the yearly average.
- Q4 shows a rebound (**72.85**), but momentum is insufficient to close the gap to 85.

## Business Implications
- Persistently operating **10–15 points below target** suggests heightened churn risk and higher **customer acquisition costs** to replace lost users.
- The **Q3 trough** indicates seasonal, product, or service issues that likely degrade satisfaction (e.g., support SLAs, feature gaps, or pricing friction).
- Without intervention, growth goals tied to **net revenue retention (NRR)** and **LTV/CAC** will be under pressure.

## Recommendations to Reach 85
The solution: **implement targeted retention campaigns**.

Specific actions:
1. **Risk Segmentation & Early-Warning Signals** — Build churn propensity models to flag at-risk cohorts by usage, support tickets, NPS, payment failures, or plan downgrades.
2. **Lifecycle & Win-Back Campaigns** — Trigger playbooks (email/in-app/CS touches) for dormant or at-risk users with value reminders, quick-start guides, and concierge onboarding.
3. **Value-Linked Incentives** — Time-boxed credits, usage-based discounts, or feature trials for cohorts with high revenue potential but declining engagement.
4. **Service Quality SLAs** — Tighten response/resolution times in Q3-like periods; publish health dashboards to build trust.
5. **Product-Led Retention** — Ship “stickiness” features (saved presets, collaboration, integrations) and reduce friction in core flows (fewer steps, smarter defaults).
6. **Measure & Iterate** — Track **logo retention**, **NRR**, **weekly active users**, and **cohort curves**; run A/B tests on campaign variants and revise quarterly.

## Files in this PR
- `data/retention_2024.csv` — Quarterly input data
- `scripts/analyse_retention.py` — Analysis and charts (matplotlib)
- `figures/trend.png` and `figures/benchmark.png` — Generated visuals
- `README.md` — This data story and instructions
- `requirements.txt` — Python dependencies

## Requirements
```text
pandas
matplotlib
```

## GitHub Pull Request Instructions
```bash
# 1) Create a new branch
git checkout -b feat/retention-2024-analysis

# 2) Add files
git add data/ scripts/ figures/ README.md requirements.txt

# 3) Commit
git commit -m "Add 2024 retention analysis, visuals, and README (email: 23f2004203@ds.study.iitm.ac.in)"

# 4) Push
git push -u origin feat/retention-2024-analysis

# 5) Open a PR on GitHub
# Go to your repo > 'Compare & pull request' and submit.
```

