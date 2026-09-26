# TEAM 4WARD — SLIDE-BY-SLIDE IMAGE/DECK PROMPTS

Use this file together with `slides_master_prompt.md`. Generate exactly one
16:9 slide for each specification below. Preserve the bottom navigation bar on
every slide.

## Slide 1 — Executive Summary

**Section:** Overview

**Title:** Engagement is useful context — but it is not wellbeing

**Intro line:** ITB can improve customer journeys by reading spending, health,
and engagement together rather than treating one score as the whole story.

**Content:** Three evidence cards:

- December spend peak: **488.0bn VND**, driven by **+187.6% transactions per
  active customer** versus February.
- Stressed-state discretionary share: **72.0% vs 38.9%** in healthy-state
  months.
- Stressed + highly engaged: **64 any-month customers; 14 repeated; 50
  transient**.

**Key message:** Build contextual, persistence-aware support — never engagement-
only targeting and never credit restriction from wellbeing scores.

Use a large central reveal, not a list of equal-weight bullets.

## Slide 2 — Table of Contents

**Title:** From spending signals to safe customer support

Show only five sections:

1. Spending landscape
2. Financial health
3. Engagement
4. Customer states
5. Action plan

Use a restrained four-step forward motif. No analysis results.

## Slide 3 — Introduction: Business Context

**Title:** ITB needs customer understanding, not another credit label

**Intro line:** The business question is how to make customer journeys more
relevant while protecting customer agency.

Show a simple problem frame:

`Observed behaviour → Customer context → Supportive journey`

Explicitly exclude:

- credit approval/rejection;
- credit pricing or limit changes;
- account locking.

## Slide 4 — Introduction: Data & Approach

**Title:** Two grains, one disciplined analytical foundation

Show two source cards:

- Customer-month CSV: one row per customer per month; 999 customers, 12 months,
  health, engagement, income, balances, ratios, and activity.
- Transaction file: one row per transaction; 1,852,394 transactions; joined by
  `consumer_id`.

Show a small join diagram and one methodology line:

> Thresholds were fixed before interpretation; customer comparisons use the
> correct customer-level grain.

Do not show technical code.

## Slide 5 — Task 1 Q1: Peak and Off-Peak

**Title:** December peaked because existing customers transacted more often

**Intro line:** The peak is an intensive-margin effect, not a larger customer
base or bigger ticket.

Main chart: monthly spend bars, December and February highlighted.

Evidence:

- December: **488.0bn VND**, **15.0% annual spend**, **280,598 transactions**.
- February: **174.4bn VND**, **5.4% annual spend**, **97,657 transactions**.
- Active customers: **918 vs 919**.
- Transactions per active customer: **305.7 vs 106.3**, **+187.6%**.
- Average ticket: **1.739m vs 1.785m**, **−2.6%**.

Key message: December was a broad-based frequency surge.

**Deep insight to preserve:** The peak is an intensive-margin change within
the observed customer base, not an extensive-margin expansion. The stable
weekday uplift and near-stable category/channel mix support a broad frequency
surge rather than a single-category or weekend-only shock. Keep the overnight
ticket premium muted and label it **Exploratory signal**; the lower recurring-
payment share does not support an automatic-payment explanation.

## Slide 6 — Task 1 Q2: Spending Mix by Health State

**Title:** Annual averages hide the signal: discretionary spending rises in
stressed-state months

**Intro line:** The difference appears when we look at the month’s observed health
state, not only at a full-year customer average.

Main chart: 100% stacked bars:

- Stressed-state: discretionary **72.0%**, essential **28.0%**.
- Healthy-state: discretionary **38.9%**, essential **61.1%**.

Callouts:

- Gap: **+33.1 percentage points**.
- Definition: monthly stressed state `<40`; monthly healthy state `>=80`.
- Each customer is averaged within the qualifying state before the state-level
  customer averages are calculated. Customers may appear in both states across
  different months.

Key message: This is a state-level association, not proof of causality.

**Deep insight to preserve:** The estimand is state-conditioned spending mix,
not a comparison of permanent annual customer groups. Keep alternative annual
averages and overlap sensitivity outside the main slide. The result is not
evidence that discretionary spending causes stress.

## Slide 7 — Task 1 Q3: Digital Gap by Region

**Title:** Digital conversion signals are narrow — and definition-dependent

**Intro line:** Under the explicit definition `online_transaction_flag = 1`,
national digital share is **21.3%**.

Main chart: province comparison for high-spend provinces below the national
benchmark:

- Đồng Nai: **20.9%**, gap **0.46 pp**.
- Hà Nội: **21.0%**, gap **0.33 pp**.

Add direct channel composition:

- Đồng Nai: POS **59.3%**, digital **20.9%**, other/QR **19.8%**.
- Hà Nội: POS **59.1%**, digital **21.0%**, other/QR **19.9%**.

Add a small methodology note:

> 41.2% would be a different metric: all non-POS channels including recurring
> payment. Do not mix the definitions.

Key message: Directional conversion signal; not proof of access or literacy
problems.

**Deep insight to preserve:** This is a definition-sensitive conversion signal,
not a universal “digital adoption” score. The selected definition is
`online_transaction_flag = 1`; all non-POS channels would be a different
metric and must not be mixed into the benchmark. Keep the alternative metric
only as a muted methodological warning, not as a second headline.

## Slide 8 — Task 1 Q4 + Q5: Category and Age Cohort

**Title:** Frequency leadership, value leadership, and the youngest high-frequency
signal are different stories

Use a split layout.

Left panel Q4:

- Frequency leader: Xăng dầu và di chuyển — **188,029 transactions**, **10.2%**.
- Value leader: Siêu thị và tạp hóa tại cửa hàng — **513.8bn VND**, **15.8%**.

Right panel Q5:

- 18–25: **77 customers**, frequency **164.07**, health **65.12**,
  essential-spend ratio **31.8%**, spend-to-income ratio **0.68**.
- Show a small age-frequency-health comparison.
- Other cohorts have essential-spend ratios of **45.9%–47.6%** and
  spend-to-income ratios of **0.68–0.71**. The distinctive 18–25 feature is the
  much lower essential share, not an unusually high spend-to-income ratio.

Add two short mechanism labels:

- Q4: frequency leadership and value leadership are different mechanisms;
  show average ticket **1.587m VND** for the frequency leader versus
  **2.916m VND** for the value leader.
- Q5: “high frequency” means an age-group average at or above the median
  age-group frequency (**164.1 transactions per customer-month**).

Key message: The youngest high-frequency cohort has the lowest health signal
among high-frequency groups, but this is a descriptive trade-off to
investigate—not proof that frequency causes lower wellbeing.

## Slide 9 — Task 2: Health Distribution and Driver Guardrail

**Title:** Health scores cluster in the middle — and score-adjacent variables
cannot be treated as independent drivers

**Intro line:** Task 2 begins by separating description from circular reasoning.

Show:

- Mean health **66.37**, median **66.31**, P10–P90 **61.32–71.96**.
- A compact distribution chart.
- Two columns:
  - Score-adjacent: spend-to-income, utilization, transaction count, active days,
    recency, diversity, online ratio.
  - Candidate transaction-derived signals: digital share, digital volatility,
    category breadth, channel breadth, monthly-spend volatility.

Key message: No candidate is a validated causal driver.

## Slide 10 — Task 2: Demographic Breakdowns

**Title:** Differences vary by age and province, but small groups limit certainty

Show compact bar/heatmap:

- Age primary bins: F **2.75**, p **0.0273**.
- Alternate bins: F **2.04**, p **0.0868**.
- Province groups with ≥10 customers: F **2.28**, p **0.000196**.
- Occupation: not inferentially tested on balanced panel because only one group
  met the minimum 10-customer size.

Key message: demographic patterns are descriptive and sensitivity-dependent.

## Slide 11 — Task 2: Stressed + Highly Engaged

**Title:** The stressed-and-engaged state exists, but persistence separates the
real support priority

**Intro line:** Same-month health and engagement are required; persistence is
checked at customer level.

Show a persistence ladder:

- Any: **64**
- Repeated ≥2 months: **14**
- Transient exactly 1 month: **50**
- Majority persistent ≥50% months: **0**

Add a small December evidence strip:

- Health delta December vs Jan–Nov: **−13.35**
- Engagement delta: **+1.61**
- Within-customer delta Spearman: **−0.18**, p **2.08e-08**

Key message: 64 is not one homogeneous target group.

## Slide 12 — Task 3: Engagement Distribution

**Title:** High engagement is widespread, not selective

**Intro line:** A high-engagement threshold is useful context but too broad for
standalone targeting.

Show distribution/crosstab:

- High engagement `>=70`: **908/908 retained customers appear at least once**.
- Middle engagement: **262 customers**, **845 customer-months**.
- Low engagement `<=30`: **0 customer-months** in this data.

Key message: The fixed high-engagement threshold is not a selective segment.

## Slide 13 — Task 3: Engagement and Health Association

**Title:** Engagement and wellbeing move together only weakly at customer level

Show:

- Customer-level Spearman rho **−0.06**, p **0.0766**.
- Same-month high engagement contains both stressed (**0.8%**) and healthy
  (**3.4%**) states.
- Next-month low-health descriptive rates: high engagement **0.5%**, middle
  engagement **2.7%**.

Use muted language and a clear “association, not causation” label.

Key message: Engagement alone is not a wellbeing label.

## Slide 14 — Task 3: Central Reveal

**Title:** Engagement ≠ Wellbeing

Create the visually distinctive hinge slide.

Left: “High engagement” — widespread behavioural activity.

Right: “Financial wellbeing” — a separate state that can be stressed, middle,
or healthy.

Center evidence:

- **64** same-month stressed + highly engaged customers.
- Only **14** repeated.
- **50** transient.
- High engagement appears across all retained customers at least once.

Key message in the largest type on the slide:

> Engagement is useful context, but it is not wellbeing.

## Slide 15 — Task 4: Segmentation Method

**Title:** Three stable behavioural segments emerge from customer-level data

**Intro line:** The model uses one row per retained customer and separates
behavioural profiles without using demographics to determine membership.

Show the pipeline:

`Balanced panel (908) → six standardized features → k=2…6 → validation → k=3`

Evidence: silhouette **0.230**, Calinski–Harabasz **280.1**,
Davies–Bouldin **1.470**, mean seed ARI **0.994**, coverage **908/908**.

Use `outputs/task4/task4_model_selection.png`.

**Key message:** K=3 balances validation, stability, interpretability, and
distinct business actions.

## Slide 16 — Task 4: Segment Size and Coverage

**Title:** Activity, spending mix, and volatility separate three customer groups

Use three count cards and `task4_cluster_profile_heatmap.png`:

- Lower-Activity Customers: **339 (37.3%)**
- Digital Discretionary Enthusiasts: **193 (21.3%)**
- High-Activity Variable Spenders: **376 (41.4%)**

Show that mean health remains close: **66.8 / 66.9 / 65.8**.

**Key message:** The clusters describe behaviour; they do not form a wellbeing
or credit-risk ranking.

## Slide 17 — Task 4: Segment Profiles and Cross-Check

**Title:** Behavioural segments need a separate wellbeing and persistence overlay

Use `task4_cluster_state_overlay.csv`:

- Lower-Activity: **41** stressed + high-engagement; **4** stressed without joint high engagement.
- Digital Discretionary: **5** stressed + high-engagement; **0** without joint high engagement.
- High-Activity Variable: **18** stressed + high-engagement; **1** without joint high engagement.

Add the persistence split: the **14 repeated** cases comprise 10 Lower-Activity
and 4 High-Activity Variable customers.

**Key message:** Model segment describes behaviour; monthly state and persistence
determine the intensity of voluntary support.

## Slide 18 — Task 4: Limitations and Implications

**Title:** Use segments to tailor journeys, then validate them on refreshed data

Two columns:

- Lower-Activity: accessible multi-channel journeys and low-friction check-ins.
- Digital Discretionary: category budgets, savings nudges, and digital controls.
- High-Activity Variable: cash-flow views, bill calendars, and optional volatility alerts.

Limitations: synthetic one-year panel, undocumented score formulas, moderate
overlap, and annual averages that mask transitions. Future work: rolling windows,
out-of-time validation, alternative clustering, uncertainty, and fairness review.

**Key message:** Use segmentation to offer voluntary support, not to restrict access.

## Slide 19 — Task 5: Customer Journey by State

**Title:** Match support intensity to persistence — not to a score label

Use a four-row journey table:

`State → Evidence → Need → Support`

Rows:

- Repeated stressed + highly engaged: 14 → repeated state → proactive support →
  opt-in human support, spending review, payment calendar, budgeting resources.
- Transient stressed + highly engaged: 50 → one month → light-touch check-in →
  in-app prompt and self-service tools.
- Stressed, non-high engagement: 5 → stressed without high engagement →
  accessible multi-channel support.
- Middle/healthy engaged: 839 → broad baseline → preventive education and
  transparent summaries.

Key message: do not escalate from one month alone.

## Slide 20 — Task 5: Prioritisation and Roadmap

**Title:** Start with small, evidence-aware pilots

Main visual: Reach × evidence-strength matrix.

Use only evidence-backed positioning:

- Repeated group: small reach, stronger persistence evidence.
- Transient group: larger reach, weaker persistence evidence.
- Broad middle/healthy group: large reach, preventive support.

Add roadmap:

`Pilot → Opt-in → Measure at 1–3 months → Review / iterate`

Label any business assumptions **ASSUMPTION**.

KPI strip:

- opt-in;
- reach;
- resource use;
- usefulness;
- repeat-stress share;
- opt-out and subgroup coverage.

## Slide 21 — Conclusion and Credit-Decision Rule

**Title:** Support wellbeing without turning wellbeing into a credit label

Show three conclusions:

1. Frequency, not ticket size, explains the December peak.
2. Spending and engagement need health context and persistence.
3. Support should be voluntary, explainable, and measured.

Large rule:

> **Never use financial_health_score, engagement, or support tiers to approve,
> deny, price, limit, or restrict credit or account access.**

Repeat the central reveal:

> **Engagement is useful context, but it is not wellbeing.**

## Slide 22 — Appendix: Definitions and Evidence Map

**Title:** Fixed definitions, evidence trail, and analytical guardrails

Show a compact evidence map:

- Task 1: `outputs/task1/task1_report.md`
- Task 2: `outputs/task2/task2_report.md`
- Task 3: `outputs/task3/task3_report.md`
- Task 4: `outputs/task4/task4_report.md`
- Task 5: `outputs/task5/task5_report.md`

Show fixed definitions:

- stressed `<40`;
- healthy `>=80`;
- high engagement `>=70`;
- low engagement `<=30`;
- balanced panel `>=10/12`;
- Q3 digital = `online_transaction_flag = 1`.

Show final methodological guardrails:

- customer-level comparisons;
- state-level association ≠ causality;
- synthetic data and undocumented score formulas;
- no credit decisions from wellbeing scores.

Keep this slide readable; it is an appendix, not a second methodology lecture.
