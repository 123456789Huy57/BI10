# Task 2 — Financial Health Analysis (canonical report)

## Methods and population

The source has 12 monthly observations for 999 customers.
The main population is the balanced panel with at least 10 observed months:
**908 retained and 91
excluded**. Customer-level means are used for inference; month-level rules require
health and engagement in the same customer-month. Outputs are listed below.

## Q2 — state-conditioned discretionary share (primary)

For each retained customer, discretionary-spend ratio is averaged only across
months with health <40 (stressed) or health >=80 (healthy). The 11 customers
appearing in both states are excluded from the primary inferential comparison.
The descriptive customer-level means (including overlap) are **71.7%**
and **39.0%** (the transaction-level
reconstruction matches the supplied customer-month ratios within
1.11e-16). For the primary inferential comparison, the
11 overlapping customers are excluded: stressed mean **70.4%**
and healthy mean **39.1%** (Welch t p=2.42e-34;
Mann–Whitney p=7.41e-31; Cohen's d=3.38).
As sensitivity/context, all-month customer means for customers ever observed
in each state are **51.2%** vs
**50.4%** in the balanced panel. The corresponding
unconditioned source-population check is **51.8% vs 50.4%**. The primary ratio
was reconstructed from transaction-level spend and `essential_spending_flag`;
the supplied customer-month ratio is used as a cross-check.

## December change versus January–November

Each retained customer's December health and engagement are compared with that
customer's January–November average. Mean health delta is **-13.35**
and mean engagement delta **1.61**; the delta correlation
is Spearman rho=-0.18 (p=2.08e-08).
The correlation is an association between two within-customer changes; it is
not a causal test.

## Same-month stressed + highly engaged sustainability

The rule is health <40 and engagement >=70 in the same month. Among retained
customers: **64 any**, **14 repeated (>=2
months)**, **0 majority/persistent
(>=50% of observed months)**, and **50 transient
(exactly one month)**. These are descriptive targeting counts, not evidence that
engagement causes stress.

## Candidate behaviours, demographics, and robustness

Candidate diagnostics were rerun on the balanced-panel customers. Score-adjacent
customer-month fields (utilization, spend-to-income, counts, recency, diversity,
online ratio and volatility) are kept separate from transaction-derived fields;
the score formula is undocumented, so none is an independent causal driver.
The full diagnostic table is `health_candidate_behaviours.csv`.

Breakdown tests (groups with >=10 customers) are:
- occupation: not tested; only 1 group(s) met the minimum 10-customer size
- age_group: F=2.75, p=0.0273, groups tested=5
- age_group_alt: F=2.04, p=0.0868, groups tested=5
- province_city: F=2.28, p=0.000196, groups tested=29
Age robustness uses the primary 18–25/26–35/36–45/46–55/56+ bins and an
alternate 18–30/31–40/41–50/51–60/61+ binning (`health_by_age_group_alt.csv`).
These are observational associations; small groups and missing months can bias
comparisons. The health score is a wellbeing indicator, not a credit score, and
must not be used to deny credit or lock accounts.

## Evidence files

`panel_retention_summary.csv`, `panel_coverage.csv`,
`q2_state_conditioned_discretionary_share.csv`, `q2_customer_state_shares.csv`,
`december_individual_deltas.csv`, `december_delta_evidence.csv`,
`stressed_high_engaged_sustainability_counts.csv`,
`stressed_high_engaged_sustainability.csv`, `health_candidate_behaviours.csv`,
`health_by_occupation.csv`, `health_by_age_group.csv`, `health_by_age_group_alt.csv`,
and `health_by_province_city.csv`, plus the retained charts.
