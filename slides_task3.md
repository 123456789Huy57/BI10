# Task 3 — Single-slide design

## Objective

Show that engagement is not a substitute for financial wellbeing.

## Recommended title

**High engagement is widespread — but it does not identify financial wellbeing**

## Main visual

Use a compact 100% stacked bar or heatmap from
`outputs/task3/task3_engagement_health_crosstab.csv`:

- High engagement (>=70): 0.8% stressed, 3.4% healthy, 95.8% middle health.
- Middle engagement: 1.5% stressed, 15.9% healthy, 82.6% middle health.
- Low engagement: no observed customer-months in this dataset.

Add a callout:

> `engagement_score >=70` covers 908/908 balanced-panel customers at least once.

## Evidence strip

- Customer-level engagement–health Spearman rho: **-0.06**, p=**0.0766**
- High-engagement customer-months: **0.5%** next-month low-health rate
- Task 2 same-month stressed + highly engaged: **64 any; 14 repeated**

## Takeaway

**Engagement is a broad behavioural signal, not a wellbeing label. Later
segmentation must combine engagement context with financial-health state and
must separate transient from repeated cases.**

## Claims to avoid

- Do not say engagement causes financial stress.
- Do not call the 0.5% transition rate a predictive model.
- Do not use the health score for credit decisions.

## Evidence

- `outputs/task3/task3_engagement_health_table.csv`
- `outputs/task3/task3_engagement_health_crosstab.csv`
- `outputs/task3/task3_customer_level_profile.csv`
