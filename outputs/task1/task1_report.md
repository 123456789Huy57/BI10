# Task 1 — Exploratory Data Analysis (canonical report)

This is the single canonical Task 1 report. It contains the required Q1–Q5
answers, the deeper pattern scan, the evidence trail, and the interpretation
limits.

## Scope and grain rules

- Source customer table: one row per customer-month.
- Source transaction table: one row per transaction.
- Customer comparisons use one aggregated row per customer.
- The health-group rule is fixed before interpretation: stressed `<40`; healthy `>=80`.
- This report is descriptive. It does not claim causation.

## Q1 — Peak and trough spending

December is the peak month with 15.0% of annual spend, while February is the trough with 5.4%. From trough to peak, transaction count changes +187.3%, active customers change -0.1%, transactions per active customer change +187.6%, and average ticket changes -2.6%. This pattern is primarily frequency-led rather than a clear increase in the value of each purchase. December transactions are also higher on every weekday versus the same weekday outside December, with weekday uplifts ranging from +74.5% to +126.9%. Weekend share is 29.7% in December versus 33.3% in other months. December category mix is broadly stable: the largest category-share shift is 0.61 percentage points, so the peak is not explained by one category taking over. Transactions from 00:00–03:59 have an average ticket +13.7% versus 04:00–23:59, but their recurring-payment share is only 2.7% versus 5.2%; therefore the data does not support calling the overnight premium an automated-recurring-payment pattern without further transaction-level identifiers.

See `q1_monthly_spending.csv`, `q1_december_weekday_check.csv`,
`q1_december_category_mix_check.csv`, `q1_seasonality_and_driver.png`, and
`q1_weekday_pattern.png`.

## Q2 — Essential versus discretionary spending

State-conditioned customer averages show 72.0% discretionary spend in stressed-state months versus 38.9% in healthy-state months, a +33.1% point difference. Financial health is treated as a monthly state: for each customer, spending mix is averaged across qualifying stressed or healthy months, then customer averages are averaged equally within each state. A customer may contribute to both states in different months. This is a state-level association, not proof that discretionary spending causes financial stress.

See `q2_health_spending_mix.csv` and `q2_essential_discretionary_by_health.png`.

## Q3 — High-spend locations with low digital share

The national digital transaction share is 21.3%. At least 2 high-spend provinces fall below that benchmark; the largest gaps are observed in Đồng Nai, Hà Nội. Direct channel calculation gives Đồng Nai: POS 59.3%, digital 20.9%, other channels 19.8%; Hà Nội: POS 59.1%, digital 21.0%, other channels 19.9%. 'Other channels' is primarily QR Payment in this source; it prevents POS from being incorrectly inferred as one minus the online flag. These are small channel-conversion signals rather than proof that customers lack access or need a specific intervention.

See `q3_province_digital_gap.csv` and `q3_province_digital_gap.png`.

## Q4 — Category leaders

Xăng dầu và di chuyển leads by transaction count with 188,029 transactions (10.2% of all transactions). Siêu thị và tạp hóa tại cửa hàng leads by total value with 513,773,547,000 VND (15.8% of total spend). Their average tickets are 1,586,933 VND and 2,916,003 VND respectively, showing whether frequency leadership and value leadership come from different purchase sizes.

See `q4_category_leaders.csv` and `q4_category_frequency_and_value.png`.

## Q5 — Age-group frequency and health

For this task, “high frequency” means an age group at or above the median age-group average of 164.1 transactions per customer-month. Among those groups, 18–25 has the lowest average health score (65.12). Its average frequency is 164.07, essential-spend ratio 31.8%, and spend-to-income ratio 0.68. Other age cohorts have essential shares from 45.9% to 47.6% and spend-to-income ratios from 0.68 to 0.71. The 18–25 cohort's distinctive signal is therefore its much lower essential-spend share, while its spend-to-income ratio is within the range observed for other cohorts. These are descriptive comparisons and do not establish a causal driver.

See `q5_age_profile.csv` and `q5_age_frequency_and_health.png`.

## Deeper pattern scan

December has the highest population-average engagement score (**79.17**) and
the lowest population-average financial health score (**54.25**), while
February health is **73.63**. This is an exploratory population-level
co-movement signal for Task 2, not proof that the same customers became less
healthy because they transacted more.

December category mix is stable, but category seasonality exists elsewhere in
the year: the all-year share ranges are **1.60 pp** for online shopping,
**1.51 pp** for travel, and **1.31 pp** for in-store shopping. Therefore,
December is not a single-category shock, but category seasonality should not be
dismissed generally.

The spending base is broad rather than dominated by a few customers: the top
customer contributes approximately **0.30%** and the top ten approximately
**2.96%** of customer-average monthly spend.

Channel shares are relatively stable over the year (range: POS **1.66 pp**,
E-commerce **1.29 pp**, QR **0.75 pp**, Mobile App **0.67 pp**, Recurring
Payment **0.32 pp**), supporting a volume increase within a broadly stable
channel structure.

The full-period customer-profile comparison remains close (**51.8%** vs
**50.4%** discretionary share), while the state-conditioned comparison in Q2 is
much larger (**72.0%** vs **38.9%**). Spend-to-income separates the groups in
the full-period profile (**0.92** vs **0.59**) but is score-adjacent and
potentially contaminated, so it is not treated as an independent driver.

## Task 1 handoff

Task 2 completed the planned customer-level checks using a balanced panel:
individual December deltas, same-month stressed/high-engagement sustainability,
candidate-behaviour diagnostics, and age-bin sensitivity. Task 3 then confirmed
that engagement alone is not a wellbeing label. The next stage is a controlled
lead-lag test, not another broad descriptive scan.
## Interpretation limits

- A high or low group average is not automatically a causal driver.
- Transaction counts are not independent customer observations.
- Extreme groups should be reviewed for sample size and sensitivity before becoming a segment or recommendation.
- `financial_health_score` is a wellbeing indicator only and must not be used to deny credit, reduce a credit limit, or lock an account.
