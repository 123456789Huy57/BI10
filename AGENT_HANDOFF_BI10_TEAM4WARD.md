# BI10 / ITB — Team 4ward Agent Handoff

## 1. Purpose of this file

This file is the consolidated handoff for the BI10 financial wellbeing and
customer engagement case. It records the agreed scope, official case-task
mapping, analytical decisions, corrected results, evidence files, slide
requirements, known limitations, and remaining work.

An incoming agent should treat this file as the operational source of truth
unless the user supplies a newer instruction or the official case brief
contradicts it.

---

## 2. User and project context

- Team: **Team 4ward**
- Business context: ITB wants to understand customer spending, engagement, and
  financial wellbeing so it can provide more relevant and supportive customer
  journeys.
- This is **not** a credit-risk, default-risk, approval, pricing, limit, or
  account-restriction exercise.
- Final deck language: English.
- Target deck style: serious, professional, competition-style, dense but
  readable, with a recognisable Team 4ward visual identity.
- Current working directory:
  `D:\Work\HỌC BUSINESS INTELLIGENCE\BI10_ROUND01_DATASET`

---

## 3. Official data sources

### Customer-month source

File: `consumer_financial_health_engagement_2025.csv`

- Grain: one row per customer per month.
- Source population: 999 customers and 12 months in 2025.
- Customer key: `consumer_id`.
- Customer-month key: `consumer_id + analysis_month`.
- Important fields include:
  - `financial_health_score`
  - `engagement_score`
  - `financial_health_segment`
  - `engagement_segment`
  - spending, income, utilization, transaction count, active days,
    recency, diversity, channel and ratio fields
  - `next_month_low_health_flag`

### Transaction source

File: `consumer_transactions_2025.parquet.gz`

- Despite the filename, this is not native Parquet.
- It is a gzip-compressed CSV and must be read with `gzip.open(...)` and
  `pandas.read_csv(...)`.
- Grain: one row per transaction.
- Approximately 1,852,394 transaction rows.
- Transaction IDs are unique.
- All 999 customer IDs join successfully to the customer data.
- Important fields include:
  - `consumer_id`
  - `activity_datetime`
  - `transaction_month`
  - `spending_category`
  - `spend_amount_vnd`
  - `transaction_channel`
  - `online_transaction_flag`
  - `essential_spending_flag`

### Data dictionary

File: `data_dictionary.xlsx`

Sheets:

- `About`
- `Transaction_Level`
- `Customer_Month`

Important dictionary facts:

- `financial_health_score` is a 0–100 financial-wellbeing indicator, **not a
  credit score**.
- Its formula is not documented.
- `engagement_score` is a 0–100 engagement score.
- Score formulas are not fully documented.
- `essential_spending_flag` identifies essential transactions.
- `spending_volatility` is documented as a coefficient of variation.
- `next_month_low_health_flag` is an analytical field only, not a default or
  credit-risk label.
- The data is synthetic.

---

## 4. Fixed analytical CONFIG

These thresholds were agreed before interpretation and must not be changed to
force a desired story:

| Definition | Rule |
|---|---|
| Stressed | `financial_health_score < 40` |
| Healthy | `financial_health_score >= 80` |
| High engagement | `engagement_score >= 70` |
| Low engagement | `engagement_score <= 30` |
| Balanced panel | Customer observed in at least 10 of 12 months |
| Minimum demographic group size | 10 customers |
| Statistical alpha | 0.05 |

Guardrails:

- Customer comparisons must use one row per customer, or an explicitly paired
  customer-level design.
- Repeated customer-month rows must not be treated as independent customers.
- State-conditioned customer-month results must be labelled as state-level
  associations.
- Do not claim causality unless a valid causal design exists.
- Do not use `financial_health_score`, `engagement_score`, or support tiers to
  approve, deny, price, limit, restrict, or lock credit/account access.
- Synthetic data and undocumented score formulas limit interpretation.
- Any business assumption must be labelled `ASSUMPTION`.
- Exploratory results must be labelled `Exploratory signal` and visually muted.

---

## 5. Official task mapping used for the final case

The user confirmed that the official case uses:

### Task 1 — Exploratory spending/consumer behaviour questions

The five official questions are:

1. Peak/off-peak month spending and extensive versus intensive margin.
2. Essential versus discretionary spending by financial-health state.
3. High-spend locations with lower digital share.
4. Category leaders by transaction frequency versus total value.
5. Age-group frequency versus financial health.

### Task 2 — Financial health and candidate behavioural context

Required content:

- Financial-health distribution.
- State-conditioned discretionary spending.
- Separation of score-adjacent variables from candidate
  transaction-derived behaviours.
- Occupation/age/province comparisons with minimum-size safeguards.
- Stressed + highly engaged persistence at any, repeated, and majority levels.

### Task 3 — Engagement versus wellbeing

Required content:

- Test whether high engagement is a reliable proxy for financial wellbeing.
- Same-month state co-occurrence.
- Customer-level engagement/health association.
- High-engagement breadth.
- Descriptive next-month transition context.
- Explain why engagement alone is unsafe as a targeting label.

### Task 4 — Customer segmentation

This is the critical scope correction.

The official Task 4 is **segmentation**, not lead-lag analysis.

Required content:

- Customer-level preprocessed dataset and documented engineered features.
- K-Means model selection across candidate values of k.
- Separation, population coverage, and seed-stability validation.
- Business labels assigned after cluster profiling.
- Demographic diagnostics kept outside cluster assignment.
- Health/engagement persistence retained as a separate overlay.
- Segment profiles, business actions, limitations, and future work.

The previously implemented lead-lag analysis is not the official Task 4
deliverable. It may only be used as supporting evidence or appendix material.

### Task 5 — Supportive customer journey and action plan

Required content:

- Translate validated evidence into supportive customer states.
- Match intervention intensity to persistence and evidence strength.
- Separate repeated from transient stressed + highly engaged cases.
- Define support, guardrails, KPIs, opt-out/human-review protections, and
  reassessment.
- Never use the segmentation as a credit decision label.

---

## 6. Central case reveal

The agreed central reveal is:

> **Engagement is useful context, but it is not wellbeing.**

The narrative progression:

1. December spending rose through transaction frequency, not larger tickets.
2. State-conditioned discretionary share is much higher in stressed-state
   months than healthy-state months.
3. High engagement is widespread and can coexist with stressed wellbeing.
4. Segmentation must combine health context, engagement, and persistence.
5. Support should be contextual, voluntary, persistence-aware, and never used
   for credit restriction.

---

## 7. Task 1 final results

Canonical report: `outputs/task1/task1_report.md`

Script: `Task 1.py`

### Q1 — Peak and trough spending

- December is the peak:
  - approximately **488.0bn VND**
  - **15.0%** of annual spend
  - **280,598 transactions**
- February is the trough:
  - approximately **174.4bn VND**
  - **5.4%** of annual spend
  - **97,657 transactions**
- December versus February:
  - transactions: approximately **+187.3%**
  - active customers: **918 versus 919**, approximately **−0.1%**
  - transactions per active customer: **305.7 versus 106.3**, **+187.6%**
  - average ticket: **1.739m versus 1.785m VND**, **−2.6%**

Interpretation:

- The peak is an intensive-margin/frequency surge among the observed customer
  base, not an extensive-margin increase in active customers.
- December transactions were higher than the same weekday outside December on
  every weekday, with uplift approximately **+74.5% to +126.9%**.
- December weekend share was lower than other months:
  **29.7% versus 33.3%**.
- December category mix was broadly stable; largest category-share shift was
  approximately **0.61 percentage points**.
- Channel shares were relatively stable:
  POS range about 1.66 pp, E-commerce 1.29 pp, QR 0.75 pp, Mobile App
  0.67 pp, Recurring Payment 0.32 pp.
- Overnight transactions (00:00–03:59) had average ticket approximately
  **+13.7%** versus 04:00–23:59.
- Overnight recurring-payment share was lower:
  **2.7% versus 5.2%**.

Claims explicitly rejected:

- Do not say ITB became the default payment method; there is no non-ITB
  denominator.
- Do not say December spending caused financial stress.
- Do not call overnight transactions automatic/recurring payments.

### Q2 — Essential versus discretionary spending

Primary state-conditioned result:

- Stressed-state months: **72.0% discretionary**
- Healthy-state months: **38.9% discretionary**
- Gap: **+33.1 percentage points**

Customer-level inferential sensitivity:

- After excluding customers appearing in both stressed and healthy states:
  - stressed: approximately **70.4%**
  - healthy: approximately **39.1%**
  - Cohen’s d: approximately **3.38**
  - Welch p: approximately **2.42e-34**
  - Mann–Whitney p: approximately **7.41e-31**

Context:

- Full-period customer averages are close:
  - source-population check: **51.8% versus 50.4%**
  - balanced-panel context: approximately **51.2% versus 50.4%**

Critical interpretation:

- Annual/full-period averages mask the state-conditioned contrast.
- The two estimands are not contradictory.
- This is a state-level association, not evidence that discretionary spending
  causes financial stress.
- The ratio was reconstructed from transaction-level data and matched the
  customer-month ratio to approximately `1.11e-16`.

### Q3 — High-spend locations with lower digital share

Current digital definition:

```text
online_transaction_flag = 1
```

- National digital transaction share: **21.3%**
- Selected high-spend provinces below benchmark:
  - Đồng Nai: digital **20.9%**, POS **59.3%**, other/QR **19.8%**, gap **0.46 pp**
  - Hà Nội: digital **21.0%**, POS **59.1%**, other/QR **19.9%**, gap **0.33 pp**

Important definition warning:

- `transaction_channel != POS` produces a different metric, approximately
  41.2%.
- QR + E-commerce + Mobile App excluding recurring payment produces another
  metric, approximately 36.3%.
- These definitions must not be mixed.
- POS share is calculated directly from `transaction_channel == POS`, not as
  `1 - online_transaction_flag`, because QR is neither POS nor online under the
  supplied flag.
- The result is a directional conversion signal, not proof of access,
  literacy, or intervention need.

### Q4 — Frequency leader versus value leader

- Frequency leader: **Xăng dầu và di chuyển**
  - **188,029 transactions**
  - **10.2%** of all transactions
  - average ticket approximately **1.587m VND**
- Value leader: **Siêu thị và tạp hóa tại cửa hàng**
  - approximately **513.8bn VND**
  - **15.8%** of total spend
  - average ticket approximately **2.916m VND**

Interpretation:

- Frequency leadership and value leadership are different mechanisms.
- Frequent purchases do not necessarily create the largest total value.

### Q5 — Age-group frequency and health

- “High frequency” is defined as an age-group average at or above the median
  age-group average: approximately **164.1 transactions per customer-month**.
- Among high-frequency groups, age 18–25 has the lowest average health:
  - **77 customers**
  - frequency **164.07**
  - health **65.12**
  - essential-spend ratio **31.8%**
  - spend-to-income ratio **0.68**

Other cohorts have essential-spend ratios of **45.9%–47.6%** and
spend-to-income ratios of **0.68–0.71**. The distinctive 18–25 signal is the
lower essential-spend share; its spend-to-income ratio is not outside the range
observed for other age cohorts.

Interpretation:

- This is a descriptive frequency–wellbeing trade-off to investigate.
- It is not evidence that frequency causes lower wellbeing.
- Do not use age as a causal segment or rationing label.

### Deeper Task 1 scan

- December population-average engagement: **79.17**, highest month.
- December population-average health: **54.25**, lowest month.
- February average health: **73.63**.
- This is population-level co-movement only.
- Spending concentration is low:
  - top customer approximately **0.30%**
  - top 10 approximately **2.96%** of customer-level spend.
- Category seasonality exists elsewhere in the year:
  - online shopping share range 1.60 pp
  - travel 1.51 pp
  - in-store shopping 1.31 pp.

Task 1 evidence files are under `outputs/task1/`, including Q1–Q5 CSVs and
charts.

---

## 8. Task 2 final results

Canonical report: `outputs/task2/task2_report.md`

Script: `Task 2.py`

### Population and panel

- Source: 999 customers with 12 monthly observations.
- Balanced panel retained: **908**.
- Excluded for insufficient coverage: **91**.

### State-conditioned spending

- Descriptive state-conditioned means:
  - stressed: **71.7%**
  - healthy: **39.0%**
- Primary mutually exclusive comparison:
  - stressed: **70.4%**
  - healthy: **39.1%**
  - Welch p: **2.42e-34**
  - Mann–Whitney p: **7.41e-31**
  - Cohen’s d: **3.38**
- 11 overlap customers were excluded from the primary inferential comparison.

### December individual deltas

For each retained customer, December was compared with that customer’s
January–November average:

- health delta: **−13.35**
- engagement delta: **+1.61**
- Spearman rho between deltas: approximately **−0.18**
- p approximately **2.08e-08**

This is an association between within-customer changes, not a causal test.

### Stressed + highly engaged persistence

Same-month rule:

```text
financial_health_score < 40
AND
engagement_score >= 70
```

- Any observed month/customer: **64**
- Repeated, at least 2 months: **14**
- Transient, exactly 1 month: **50**
- Majority persistent, at least 50% of observed months: **0**

This distinction is important for Task 5:

- 14 repeated cases are the strongest support priority.
- 50 transient cases should receive lighter-touch support.
- A single stressed month must not trigger escalation.

### Candidate behaviours and demographics

- Score-adjacent fields are kept separate from transaction-derived candidates.
- Score-adjacent examples:
  - utilization
  - spend-to-income
  - transaction count
  - active days
  - recency
  - diversity
  - online ratio
  - documented volatility fields
- No candidate is treated as an independent causal driver because score
  formulas are undocumented.
- Age primary bins:
  - F approximately **2.75**
  - p approximately **0.0273**
- Alternate age bins:
  - F approximately **2.04**
  - p approximately **0.0868**
- Province:
  - F approximately **2.28**
  - p approximately **0.000196**
- Occupation was not inferentially tested because only one group met the
  minimum 10-customer size.

All demographic findings are observational and sensitivity-dependent.

---

## 9. Task 3 final results

Canonical report: `outputs/task3/task3_report.md`

Script: `Task 3.py`

### Engagement bands

- High engagement: `engagement_score >=70`
- Middle engagement: between high and low thresholds
- Low engagement: `engagement_score <=30`

Results:

- High engagement appears at least once for **908/908** retained customers.
- Middle engagement:
  - **262 customers**
  - **845 customer-months**
- Low engagement:
  - **0 customer-months** in this data.

### Engagement/health relationship

Customer-level average engagement versus average health:

- Spearman rho approximately **−0.06**
- p approximately **0.0766**

Same-month high-engagement composition:

- stressed approximately **0.8%**
- healthy approximately **3.4%**
- remaining middle health.

Descriptive next-month low-health rates:

- high engagement: approximately **0.5%**
- middle engagement: approximately **2.7%**

Interpretation:

- High engagement is widespread, not selective.
- High engagement can coexist with both stressed and healthy states.
- Engagement is a behavioural context signal, not a wellbeing label.
- Next-month rates are descriptive transition evidence, not a predictive model,
  default model, or credit-risk label.

Any lead-lag work is supporting evidence only and is not the official Task 4
deliverable.

---

## 10. Task 4 final results — official segmentation

Canonical report: `outputs/task4/task4_report.md`

Script: `Task 4.py`

### Method

- Balanced panel: at least 10/12 months; one row per customer.
- Primary segmentation: K-Means++ on six standardized customer-level features:
  mean health, engagement, transaction count, discretionary share, online share,
  and spending volatility.
- Candidate solutions `k=2..6` were compared using silhouette,
  Calinski–Harabasz, Davies–Bouldin, group sizes, interpretation, and actions.
- Stability was tested across 20 seeds using adjusted Rand index.
- Demographics are profile-only and do not determine cluster membership.
- Monthly health/engagement states and persistence are retained as a separate
  post-model overlay.

### Final model

The selected solution is **k=3** with 100% coverage of 908 retained customers:

| Business segment | Customers | Share |
|---|---:|---:|
| Lower-Activity Customers | **339** | **37.3%** |
| Digital Discretionary Enthusiasts | **193** | **21.3%** |
| High-Activity Variable Spenders | **376** | **41.4%** |

Validation:

- silhouette: **0.230**
- Calinski–Harabasz: **280.1**
- Davies–Bouldin: **1.470**
- mean seed-stability ARI: **0.994**
- minimum seed-stability ARI: **0.989**

Mean health is close across the three clusters (**66.8 / 66.9 / 65.8**), so
the result must be described as behavioural segmentation rather than a wellbeing
or credit-risk ranking.

### Wellbeing-state overlay

The original 839 / 64 / 5 counts remain useful as a separate support-state
overlay, not the primary customer segmentation:

- 839: no stressed month observed; high engagement observed.
- 64: stress observed with high engagement.
- 5: stress observed without joint high engagement.

Because customers can move between monthly states, this overlay uses explicit
precedence and must not be presented as a conventional cross-sectional 2x2.

Key outputs:

- `outputs/task4/task4_preprocessed_customer_dataset.csv`
- `outputs/task4/task4_model_selection.csv`
- `outputs/task4/task4_stability_validation.csv`
- `outputs/task4/task4_cluster_profiles.csv`
- `outputs/task4/task4_cluster_state_overlay.csv`
- `outputs/task4/task4_customer_segmentation.csv`

### Stale evidence removed

The old lead-lag Task 4 output files were removed from `outputs/task4/` so an
agent or slide generator does not accidentally treat them as the official
Task 4 result.

---

## 11. Task 5 final results

Canonical report: `outputs/task5/task5_report.md`

Script: `Task 5.py`

Task 5 now reads the official Task 4 segmentation file:

```text
outputs/task4/task4_customer_segmentation.csv
```

Support tiers:

| Support tier | Customers |
|---|---:|
| Repeated stressed + highly engaged | **14** |
| Transient stressed + highly engaged | **50** |
| Stressed, non-high engagement | **5** |
| Middle/healthy engaged | **839** |

Recommended support:

### Repeated stressed + highly engaged — 14

- Proactive, opt-in human support.
- Spending review.
- Payment calendar.
- Budgeting/referral resources.
- No credit-term changes.

### Transient stressed + highly engaged — 50

- Light-touch in-app check-in.
- Short budgeting prompt.
- Self-service payment-calendar tools.
- Do not escalate from one month.

### Stressed, non-high engagement — 5

- Accessible financial-wellbeing education.
- Optional outreach through multiple channels.
- Do not infer risk intent or disengagement intent.

### Middle/healthy engaged — 839

- Preventive education.
- Transparent spend summaries.
- Optional wellbeing tools.
- Avoid unnecessary intervention.

Guardrails:

- Opt-out.
- Human review.
- Explanation of the signal.
- Appeal path.
- Privacy minimisation.
- Monitor reach, opt-out, and subgroup coverage.
- Never ration support using age, gender, province, or occupation.
- Never use health/engagement/support tiers for credit decisions.

Suggested metrics:

- opt-in rate
- reach
- contactability
- resource use
- self-reported usefulness
- repeat-stress share
- joint-month share
- differential opt-out/contact rates
- subgroup coverage

Suggested reassessment:

- 1–3 months, labelled as an analytical/business planning convention.

---

## 12. Final slide/deck requirements

Final deck:

- English.
- 16:9.
- Exactly 22 slides.
- Every slide has a bottom navigation bar.
- Navigation:

```text
SPENDING LANDSCAPE | FINANCIAL HEALTH | ENGAGEMENT | CUSTOMER STATES | ACTION PLAN
```

- Active section highlighted.
- Do not use the phrase “Speaker takeaway”.
- Use `KEY MESSAGE` or a visually dominant conclusion sentence.
- Analytical slide architecture:

```text
Title → Intro/summary → Analysis content → Key message
```

### Team 4ward visual identity

Recommended palette:

- deep navy: `#102A43`
- 4ward teal: `#0F766E`
- evidence blue: `#2563EB`
- caution amber: `#D97706`
- stressed coral: `#C2415B`
- healthy green: `#2F855A`
- neutral slate: `#64748B`
- warm off-white: `#F8FAFC`

Style:

- professional financial-services tone;
- analytical, calm, human-centred;
- subtle forward/arrow motif;
- no childish or overly playful design;
- high contrast and accessible typography;
- dense but readable;
- emphasize evidence-backed claims;
- mute exploratory/uncertain material.

### Final slide allocation

1. Executive Summary
2. Table of Contents
3. Business Context
4. Data & Approach
5. Task 1 Q1 — Peak/off-peak spending
6. Task 1 Q2 — Spending mix by health state
7. Task 1 Q3 — Digital gap by region
8. Task 1 Q4 + Q5 — Category and age cohort
9. Task 2 — Health distribution and score guardrail
10. Task 2 — Demographic breakdowns
11. Task 2 — Stressed + highly engaged persistence
12. Task 3 — Engagement distribution
13. Task 3 — Engagement/health association
14. Task 3 — Central reveal: Engagement ≠ Wellbeing
15. Task 4 — Segmentation method
16. Task 4 — Segment size and coverage
17. Task 4 — Segment profiles and wellbeing overlay
18. Task 4 — Limitations and implications
19. Task 5 — Customer journey by segment/state
20. Task 5 — Prioritisation and roadmap
21. Conclusion and credit-decision rule
22. Appendix: definitions and evidence map

### Key slide content reminders

#### Slide 5

Make the intensive-margin/frequency explanation dominant. Include the
Dec-versus-Feb mechanism panel and a small evidence strip.

#### Slide 6

Make clear that 72.0% versus 38.9% is state-conditioned, while 51.8% versus
50.4% is full-period context. Do not show the old pseudo-replicated p-value.

#### Slide 7

Show the explicit online definition and warn that other digital definitions
produce different benchmarks.

#### Slide 8

Split Q4 and Q5 visibly:

- frequency leader versus value leader, including average-ticket mechanism;
- age 18–25 high-frequency/low-health descriptive signal, including median
  threshold and supporting ratios.

#### Slides 15–18

Use the official segmentation output. Show:

- fixed thresholds;
- one row per customer;
- k=3 coverage: 339 / 193 / 376;
- 100% coverage of the 908-customer balanced panel;
- model-selection and seed-stability evidence;
- 839 / 64 / 5 wellbeing-state overlay kept separate;
- persistence split and business actions;
- moderate overlap reported honestly.

#### Slides 19–20

Connect segment/state → evidence → need → intervention. Repeated and transient
stressed + engaged must not receive identical treatment.

#### Slide 21

State clearly:

> Never use financial_health_score, engagement, or support tiers to approve,
> deny, price, limit, or restrict credit or account access.

Repeat:

> Engagement is useful context, but it is not wellbeing.

---

## 13. Important files

### Analysis scripts

- `Task 1.py`
- `Task 2.py`
- `Task 3.py`
- `Task 4.py`
- `Task 5.py`

### Canonical reports

- `outputs/task1/task1_report.md`
- `outputs/task2/task2_report.md`
- `outputs/task3/task3_report.md`
- `outputs/task4/task4_report.md`
- `outputs/task5/task5_report.md`

### Final evidence tables

- `outputs/task1/`
- `outputs/task2/`
- `outputs/task3/`
- `outputs/task4/task4_customer_segmentation.csv`
- `outputs/task4/task4_preprocessed_customer_dataset.csv`
- `outputs/task4/task4_model_selection.csv`
- `outputs/task4/task4_cluster_profiles.csv`
- `outputs/task4/task4_cluster_state_overlay.csv`
- `outputs/task4/task4_stability_validation.csv`
- `outputs/task4/task4_kmeans_validation.csv`
- `outputs/task5/task5_customer_tiers.csv`
- `outputs/task5/task5_final_team_table.csv`

### Slide prompts

- `slides_master_prompt.md`
- `slides_1_22_prompts.md`
- `slides_introduction.md`
- `slides_task1_q1.md`
- `slides_task1_q2.md`
- `slides_task3.md`
- `slides_task4.md`
- `slides_task5.md`
- `analysis_prompts_and_slide_map.md`

---

## 14. Corrections already made

### Pseudo-replication correction

The original Task 1 Q2 analysis treated repeated customer-month rows as
independent customers. That was wrong.

Old result:

- approximately p `6.29e-50`
- Cohen’s d `3.15`
- based on repeated rows, not unique customers.

Corrected approach:

- customer-level aggregation and/or state-conditioned customer-level means;
- overlap sensitivity;
- correct inferential grain.

The corrected conclusion remains strong, but the old p-value must not be used.

### Task 4 scope correction

The previous Task 4 implementation was lead-lag analysis. That did not match
the official case. It was replaced with customer segmentation.

### Stale output cleanup

Old lead-lag CSVs were removed from `outputs/task4/`.

### Prompt cleanup

The master prompt and slide-by-slide prompt no longer present lead-lag as
official Task 4. Lead-lag is supporting evidence/appendix only.

### Task 1 deep-insight prompt update

The slide prompt now explicitly preserves:

- intensive-margin explanation;
- stable weekday/category/channel context;
- overnight signal as exploratory;
- state-conditioning versus annual averaging;
- digital-definition sensitivity;
- category frequency/value average-ticket mechanism;
- age median-frequency threshold and supporting ratios.

---

## 15. Known limitations and unresolved decisions

1. The original official brief file is not present in the current workspace.
   The task mapping above is based on the user-provided official outline in the
   conversation. If a newer official brief is supplied, re-audit against it.
2. The dataset’s documented segment labels are consumer-month derived labels;
   the final Task 4 model uses customer-level K-Means with a separate state overlay.
3. K=3 has high seed stability but only moderate statistical separation. Do not
   describe the groups as naturally isolated or permanent customer identities.
4. Annual customer-level means can mask transitions. Preserve the separate
   monthly wellbeing and persistence evidence.
5. The deck has not yet been rendered into a final PowerPoint/image deck.
6. Before final delivery, perform visual QA:
   - exactly 22 slides;
   - navigation bar at the bottom of every slide;
   - no stale lead-lag Task 4 wording;
   - no unreadable dense text;
   - no stale pseudo-replication statistics;
   - no unsupported causal or credit-risk claims;
   - all chart labels and numbers match the evidence files.

---

## 16. Recommended next action for the incoming agent

1. Read this handoff.
2. Read the five canonical reports.
3. Read `slides_master_prompt.md` and `slides_1_22_prompts.md`.
4. Do not redesign the analytical scope without user confirmation.
5. If producing the deck, use only the final evidence files listed above.
6. Run a final consistency/visual QA before delivering the deck.

