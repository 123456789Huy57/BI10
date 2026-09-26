# Task 4 — Customer segmentation slide design

## Slide 15 — Method and model selection

**Title:** Three stable behavioural segments emerge from customer-level data

Show the pipeline:

`Balanced panel (908) → six standardized features → k=2…6 → stability and business review → k=3`

Model features: mean health, engagement, monthly transactions, discretionary
share, online share, and spending volatility. Demographics are profile-only.

- K=3 silhouette: **0.230**
- Calinski–Harabasz: **280.1**
- Davies–Bouldin: **1.470**
- Mean seed-stability ARI: **0.994**; minimum **0.989**
- Coverage: **908/908** retained customers

Use `outputs/task4/task4_model_selection.png` as the main visual.

**KEY MESSAGE:** K=3 balances validation, stable coverage, interpretability,
and a distinct action for each group; extra clusters mostly subdivide the same
behavioural patterns.

## Slide 16 — Segment size and profile

**Title:** Activity, spending mix, and volatility—not wellbeing—separate the groups

Use `task4_cluster_profile_heatmap.png` with three count cards:

- Lower-Activity Customers: **339 (37.3%)**
- Digital Discretionary Enthusiasts: **193 (21.3%)**
- High-Activity Variable Spenders: **376 (41.4%)**

Highlight that mean health is close across segments: **66.8 / 66.9 / 65.8**.

**KEY MESSAGE:** The clusters explain behavioural differences; they do not form
a financial-health or credit-risk ranking.

## Slide 17 — Profile and wellbeing overlay

**Title:** Behavioural segments need a separate wellbeing and persistence overlay

Use `task4_cluster_state_overlay.csv`:

- Lower-Activity: 41 stressed + high-engagement; 4 stressed without joint high engagement.
- Digital Discretionary: 5 stressed + high-engagement; 0 without joint high engagement.
- High-Activity Variable: 18 stressed + high-engagement; 1 without joint high engagement.

Show the persistence subset separately: 14 repeated cases in total, comprising
10 Lower-Activity and 4 High-Activity Variable customers.

**KEY MESSAGE:** The model segment describes behaviour; monthly health state and
persistence determine the intensity of voluntary support.

## Slide 18 — Actions, limitations, and future work

**Title:** Use segments to tailor journeys, then validate them on refreshed data

- Lower-Activity: accessible multi-channel journeys and low-friction check-ins.
- Digital Discretionary: category budgets, savings nudges, and digital controls.
- High-Activity Variable: cash-flow views, bill calendars, and optional volatility alerts.

Limitations: synthetic one-year panel, undocumented score formulas, moderate
cluster overlap, and annual averages that can mask transitions.

Future work: rolling windows, out-of-time validation, GMM/hierarchical comparison,
assignment uncertainty, fairness monitoring, and controlled pilots.

**KEY MESSAGE:** Segments support voluntary customer journeys; they must never
approve, deny, price, limit, or restrict credit or account access.
