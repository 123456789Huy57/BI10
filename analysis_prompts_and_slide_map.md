# BI10 — Five-task analysis prompts and slide map

This document is the working brief for the team. Each task has one purpose,
one final table/report, and a fixed slide allocation. Results are descriptive
unless explicitly labelled otherwise. No task may use `financial_health_score`
for credit approval, rejection, limit reduction, or account locking.

## Task 1 — Exploratory behaviour landscape

### Prompt

> Using the transaction-level and customer-month data, answer the five official
> exploratory questions: identify peak/trough spending and decompose extensive
> versus intensive margin; compare essential/discretionary spending in health
> states; identify high-spend locations with lower digital share using an explicit
> digital definition; compare category frequency versus value leaders; and
> compare age-group frequency with financial health. Use transaction-level grain
> for transaction questions and customer-level grain for customer comparisons.
> Check weekday/category/channel alternatives only to validate the main pattern.
> Report evidence, practical meaning, uncertainty, and claims that are not
> supported. Do not infer causality.

### Final outputs

- Canonical report: `outputs/task1/task1_report.md`
- Final team tables: Q1–Q5 CSV files under `outputs/task1/`
- Slide files: `slides_task1_q1.md`, `slides_task1_q2.md`

### Slide allocation

- **Slide 5 — Q1:** December peak is frequency-led.
- **Slide 6 — Q2:** State-conditioned discretionary spending is sharply higher
  in stressed-state months; annual averages hide the signal.
- **Slide 7 — Q3:** Digital definition and high-spend province gap.
- **Slide 8 — Q4:** Frequency leader versus value leader.
- **Slide 9 — Q5:** Age-frequency-health trade-off.

## Task 2 — Financial health states and candidate behaviours

### Prompt

> On a balanced customer panel with at least 10 of 12 months, describe the
> financial-health distribution, compare discretionary spending within stressed
> and healthy states at customer level, separate score-adjacent variables from
> candidate transaction-derived behaviours, test occupation/age/province
> breakdowns with minimum group sizes, and quantify stressed + highly engaged
> persistence at any, repeated, and majority levels. Reconstruct key ratios from
> transactions where possible. Do not treat repeated customer-month rows as
> independent customers and do not claim a causal driver when score construction
> is undocumented.

### Final outputs

- Canonical report: `outputs/task2/task2_report.md`
- Evidence tables: `outputs/task2/`

### Slide allocation

- **Slide 10 — Q2 health distribution and score guardrail.**
- **Slide 11 — State-conditioned spending mix and overlap sensitivity.**
- **Slide 12 — Candidate behaviour and demographic evidence.**
- **Slide 13 — Stressed + highly engaged persistence: 64 any, 14 repeated,
  50 transient.**

## Task 3 — Engagement versus wellbeing

### Prompt

> Test whether high engagement is a reliable proxy for financial wellbeing.
> Use the balanced panel, fixed engagement thresholds, same-month state
> co-occurrence, customer-level score association, and next-month descriptive
> transition rates. Explain why high engagement alone is too broad or unsafe as
> a targeting label. Keep derived-score circularity and credit-decision
> restrictions explicit.

### Final outputs

- Canonical report: `outputs/task3/task3_report.md`
- Final table: `outputs/task3/task3_engagement_health_table.csv`
- Crosstab: `outputs/task3/task3_engagement_health_crosstab.csv`

### Slide allocation

- **Slide 14 — Engagement is widespread but does not identify wellbeing.**

## Task 4 — Customer segmentation

### Prompt

> Build the required customer segmentation at one row per customer. Use K-Means
> on documented, standardized customer-level features; compare candidate k,
> validate separation and seed stability, verify 100% coverage, assign labels
> after profiling, and compare group metrics side by side. Keep monthly
> financial-health/persistence states as a separate post-model overlay. Use
> demographics for profiling and bias review, not cluster assignment. Do not
> call behavioural segments wellbeing or credit-risk labels.

### Final outputs

- Canonical report: `outputs/task4/task4_report.md`
- Preprocessed table: `outputs/task4/task4_preprocessed_customer_dataset.csv`
- Customer file: `outputs/task4/task4_customer_segmentation.csv`
- Model selection: `outputs/task4/task4_model_selection.csv`
- Cluster profiles: `outputs/task4/task4_cluster_profiles.csv`
- Stability validation: `outputs/task4/task4_stability_validation.csv`

### Slide allocation

- **Slide 15 — Segmentation method, model selection, and stability.**
- **Slide 16 — Segment size, coverage, and profile differences.**
- **Slide 17 — Behavioural segments with wellbeing/persistence overlay.**
- **Slide 18 — Limitations and implications for support design.**

## Task 5 — Support strategy and safe targeting

### Prompt

> Convert validated Task 1–4 evidence into supportive customer states and
> intervention tiers. Separate repeated from transient stressed + highly engaged
> cases, do not target high engagement alone, define recommended support,
> guardrails, success metrics, and uncertainty. Recommendations must be
> supportive and opt-in; financial health is never a credit decision label.
> Produce one final team table and one recommendation slide.

### Final outputs

- Canonical report: `outputs/task5/task5_report.md`
- Final team table: `outputs/task5/task5_final_team_table.csv`
- Slide design: `slides_task5.md`

### Slide allocation

- **Slides 19–20 — Customer journeys, prioritisation, and roadmap.**

## Cross-task consistency checklist

- Same thresholds: stressed `<40`, healthy `>=80`, high engagement `>=70`,
  low engagement `<=30`, balanced panel `>=10/12`.
- Customer comparisons use one customer-level observation or a paired design.
- Q2 primary result is state-conditioned **72.0% vs 38.9%**; annual
  **51.8% vs 50.4%** is sensitivity/context only.
- Q3 digital share means `online_transaction_flag = 1`; it is not automatically
  all non-POS channels.
- Task 3 high engagement is broad: 908/908 retained customers appear in it.
- Task 4 uses a three-cluster customer-level K-Means model, with a separate
  wellbeing/persistence overlay and 100% retained-population coverage.
- Any lead-lag analysis is supporting evidence, not the Task 4 deliverable.
- No causal or credit-risk claim is made from any task.

## Proposed five-task slide sequence

1. Cover
2. Executive question / central hypothesis
3. Dataset and approach
4. Analytical guardrails
5–9. Task 1 Q1–Q5
10–13. Task 2
14. Task 3
15. Task 4
16. Task 5 recommendation
17–18. Task 4 segmentation
19–20. Task 5 support strategy and roadmap
21. Integrated conclusion and credit-decision rule
22. Appendix: definitions and evidence map

This is an analytical outline, not the final visual deck. The final deck may
compress or combine slides while preserving one clear takeaway per slide.
