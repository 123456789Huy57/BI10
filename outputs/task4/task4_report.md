# Task 4 — Customer Segmentation (canonical report)

## Executive finding

The data supports **three behavioural segments**, rather than forcing the
six optional labels in the brief. The solution separates customers mainly by
activity, discretionary/digital mix, and spending volatility. Mean financial
health remains close across all three groups, reinforcing the central finding:
engagement is useful context, but it is not wellbeing.

## Preprocessing and feature engineering

- Customer-month records were aggregated to one row per customer.
- The balanced-panel rule retained **908/999 customers** with at least 10 months.
- Six complete, finite features were standardized with `StandardScaler`: health,
  engagement, transaction count, discretionary share, online share, and spending volatility.
- Demographics, income, credit limit, utilization, and wellbeing states were
  retained for post-model profiling rather than allowed to determine clusters.
- Essential share was excluded because it is the complement of discretionary share.
- Active days was retained for profiling but excluded from the model because it
  strongly overlaps with engagement and transaction activity.

## Model selection and validation

K-Means++ was evaluated for `k=2..6` with 50 starts per candidate. Selection
considered statistical separation, stability, minimum group size, interpretability,
and whether an additional split created a distinct business action. The final
choice is **k=3**:

- silhouette **0.230**;
- Calinski–Harabasz **280.1**;
- Davies–Bouldin **1.470**;
- smallest cluster **193 customers**;
- mean seed-stability ARI **0.994**,
  minimum **0.989** across 20 seeds.

Repeating the clustering with other random seeds gives almost the same three
groups. Resampling the customers changes them more (average ARI about 0.9), and
the silhouette of 0.230 is low, so read these as descriptive groups, not as fixed
types of customer. `outputs/task4/task4_so_sanh_so_nhom.csv` compares k=3 to k=6.

Validation indicates moderate overlap rather than perfectly isolated customer
types. This is reported as a limitation instead of manufacturing extra segments.

## Segment profiles

| Business segment | Customers | Share | Health | Engagement | Monthly transactions | Discretionary | Online | Volatility | Ever stressed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lower-Activity Customers | 339 | 37.3% | 66.8 | 74.9 | 90.3 | 49.6% | 19.1% | 1.42 | 45 |
| Digital Discretionary Enthusiasts | 193 | 21.3% | 66.9 | 80.6 | 209.5 | 59.6% | 23.7% | 1.20 | 5 |
| High-Activity Variable Spenders | 376 | 41.4% | 65.8 | 79.6 | 221.4 | 49.4% | 20.5% | 1.90 | 19 |

Names were assigned after fitting from observed profiles. They were not model
inputs or predetermined outcomes.

## Business actions

| Segment | Recommended action | Guardrail |
|---|---|---|
| Lower-Activity Customers | Use simple multi-channel journeys and low-friction financial check-ins; test contactability first. | Lower activity is not disengagement intent or credit risk. |
| Digital Discretionary Enthusiasts | Offer opt-in spend summaries, category budgets, savings nudges, and transparent digital controls. | High discretionary share is not evidence of financial stress. |
| High-Activity Variable Spenders | Offer cash-flow views, bill calendars, anomaly explanations, and optional volatility alerts. | Volatility is descriptive and must not restrict an account. |

Financial-health state and persistence remain a separate overlay. A customer in
any behavioural segment may require transient or repeated support. The overlay
uses explicit precedence because customers move between monthly states; it is
not a conventional cross-sectional 2x2.

## Coverage controls

- Exactly one model segment for **908/908 customers**.
- No duplicate customer IDs; segment totals reconcile to the balanced panel.
- No missing or infinite model inputs.
- Demographics were used for bias diagnostics, not cluster assignment.

## Limitations and future work

1. The data is synthetic and covers one year; external validity is unknown.
2. Health and engagement are undocumented derived scores and may overlap with
   behavioral inputs; they are not independent causal drivers.
3. Moderate overlap means segments summarize patterns rather than permanent identities.
4. Annual averaging can mask seasonality. Future work should use rolling windows,
   out-of-time validation, transition analysis, and refreshed data.
5. Compare GMM and hierarchical clustering, quantify assignment uncertainty, and
   test stability after refresh before operational rollout.
6. Pilot actions with consent, human review, fairness monitoring, and outcome
   measurement. Never use segments to approve, deny, price, limit, or restrict credit.

## Evidence files

The output directory contains the preprocessed dataset, scaled feature matrix,
feature dictionary and correlation matrix, model-selection table, stability results, segment profiles,
demographic diagnostics, wellbeing overlay, recommendations, final assignments,
and three presentation-ready charts.
