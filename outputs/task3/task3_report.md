# Task 3 — Engagement versus Financial Wellbeing (canonical report)

## Objective

Task 3 tests the central question: **does high engagement automatically indicate
better financial wellbeing?**

The context comes from Task 1 and Task 2: December engagement increased while
health fell, and the stressed + highly engaged state exists for 64 customers.
The main barrier is that both scores are derived indicators with undocumented
formulas. Therefore this report describes co-occurrence and transition signals;
it does not call engagement an independent cause of health.

## Method

- Use the balanced panel: customers observed in at least 10 of 12 months.
- Use one row per customer-month for state co-occurrence.
- Use one row per customer for the primary rank-correlation check.
- High engagement is fixed at `engagement_score >= 70`; low engagement at
  `<=30`; stressed health is `<40`; healthy health is `>=80`.
- The next-month flag is used only where it is observed; it is not a credit-risk
  label.

## Final team table

| Engagement band | Customers | Customer-months | Avg engagement | Avg health | Stressed share | Healthy share | Next-month low-health rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| High engagement (>=70) | 908 | 10,051 | 79.0 | 66.0 | 0.8% | 3.4% | 0.5% |
| Middle engagement | 262 | 845 | 66.9 | 71.0 | 1.5% | 15.9% | 2.7% |
| Low engagement (<=30) | 0 | 0 | — | — | — | — | — |

## Main finding

High engagement is **not equivalent to high financial wellbeing**. In fact,
`engagement_score >=70` covers all 908
balanced-panel customers at least once, so this threshold is too broad to be a
useful standalone targeting rule. The high-engagement band still contains both
healthy and stressed states, so engagement should be treated as a behavioural
signal that requires health context, not as a proxy for wellbeing.

At customer level, the Spearman correlation between average engagement and
average health is **-0.06** (p=0.0766).
This is a descriptive association between two derived scores, not evidence that
engagement improves or harms health.

Among high-engagement customer-months with an observed next month, the
next-month low-health rate is **0.5%**, versus **2.7%** for
middle-engagement customer-months. This is a descriptive transition contrast,
not a predictive model or credit-risk label; Task 4 builds the required
customer segmentation. Any timing analysis is supporting evidence only.

## What this changes for the case

Task 3 strengthens, rather than overturns, the earlier tasks:

- Task 1 established broad activity and spending patterns.
- Task 2 showed that the stressed-state spending mix is materially different and
  that most stressed + highly engaged cases are transient.
- Task 3 shows why engagement alone cannot be used to select or label customers.

## Recommended next steps

1. Use a two-signal state rule in later segmentation: engagement plus wellbeing
   context, never engagement alone.
2. Separate transient and repeated stressed + highly engaged cases.
3. In Task 4, build customer-level behavioural segments and retain health state,
   engagement context, and persistence as a separate support overlay. Any
   transition analysis is supporting evidence, not the segmentation deliverable.

## Evidence files

- `task3_engagement_health_table.csv`
- `task3_customer_level_profile.csv`
- `task3_engagement_health_crosstab.csv`
- `Task 3.py`
