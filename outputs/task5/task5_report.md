# Task 5 — Supportive customer-state interventions (canonical report)

## Objective

Translate the evidence from Tasks 2–4 into supportive, testable intervention
tiers. This is a wellbeing-support design, **not a credit decision or risk
classification**. `financial_health_score` is used only to describe the
pre-specified wellbeing state; it must not be used to approve, deny, price, or
restrict credit.

## Method and evidence

- Balanced panel: customers observed in at least 10 of 12 months (908 retained).
- States are assigned from same-month observations: stressed `<40`, healthy `>=80`,
  and highly engaged `>=70`.
- Tier precedence is repeated stressed + highly engaged (at least two months),
  transient stressed + highly engaged (exactly one), stressed non-high engagement,
  then middle/healthy engaged.
- Persistence is customer-level: joint months and joint-month share. Repeated
  and transient are descriptive persistence labels, not causal or predictive labels.
- Task 2 evidence: stressed/high-engagement states and spending context, including
  discretionary share; Task 3 evidence: high engagement is not equivalent to
  wellbeing; Task 4 evidence: the three behavioural K-Means segments and the
  separate wellbeing/persistence overlay. Any lead-lag analysis is supporting evidence only and
  does not establish direction or causality.

## Final team table

| Support state | Customers | Customer-months | Mean joint months | Median joint months | Joint-month share | Mean discretionary share | Next-month low-health rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Repeated stressed + highly engaged | 14 | 168 | 2.21 | 2 | 18.5% | 50.9% | 20.8% |
| Transient stressed + highly engaged | 50 | 600 | 1.00 | 1 | 8.3% | 51.2% | 6.9% |
| Stressed, non-high engagement | 5 | 60 | 0.00 | 0 | 0.0% | 51.8% | 5.5% |
| Middle/healthy engaged | 839 | 10,068 | 0.00 | 0 | 0.0% | 51.7% | 0.0% |

The panel contains **14 repeated** and **50 transient**
stressed + highly engaged customers. The repeated group is a small, persistent
support priority; the transient group should receive lighter-touch support.
The table is descriptive and should not be read as evidence that engagement
causes stress or that any state predicts default.

## Recommended supportive interventions

| Support state | Recommended intervention |
|---|---|
| Repeated stressed + highly engaged | Offer proactive, opt-in human support: a spending review, payment calendar, and budgeting/referral resources; check in without changing credit terms. |
| Transient stressed + highly engaged | Offer a low-friction in-app check-in, short budgeting prompt, and self-service payment-calendar resources; avoid escalation from one month. |
| Stressed, non-high engagement | Offer accessible financial-wellbeing education and optional outreach through more than one channel; do not infer disengagement or risk intent. |
| Middle/healthy engaged | Provide preventive education, transparent spend summaries, and opt-in wellbeing tools; avoid unnecessary intervention. |

## Guardrails

1. Do not use `financial_health_score`, engagement, or these tiers to deny,
   price, limit, or otherwise restrict credit or account access.
2. Use the tiers only for opt-in wellbeing support; explain the signal, allow
   opt-out, and provide human review and an appeal path.
3. Do not contact a customer solely because of one stressed month; preserve the
   transient/repeated distinction and reassess with new same-month data.
4. Minimize data, protect sensitive attributes, monitor reach and differential
   opt-out/contact rates, and never use age, gender, province, or occupation to
   ration support.

## Success metrics and test design

Track opt-in rate, reach, contactability, resource use, repeat-stress share,
within-customer joint-month share, and self-reported usefulness. Compare
offer-versus-usual-care or staggered rollout groups where ethically and
operationally appropriate. Pre-specify a 1–3 month reassessment window and
report confidence intervals and subgroup coverage. A successful program means
support is usable and voluntary and observed wellbeing indicators stabilize;
these metrics do not establish that the intervention caused the change.

## Uncertainty and limitations

The source has 12 monthly observations, missing months for some customers, and
derived scores with undocumented formulas. Monthly rows repeat customers, so
customer-level persistence is emphasized. The next-month flag and health change
are observational transition evidence, not default outcomes. Spending ratios
are descriptive and may be score-adjacent. No causal effect, treatment effect,
or credit-risk claim is made. Counts may change with refreshed data and the
fixed thresholds are analytical conventions, not clinical or regulatory cutoffs.

## Evidence files

- `task5_final_team_table.csv`
- `task5_customer_tiers.csv`
- `task5_segment_support_overlay.csv`
- `../task4/task4_customer_segmentation.csv`
- `Task 5.py`
