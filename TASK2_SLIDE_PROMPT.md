# PROMPT TẠO SLIDES — TASK 2: FINANCIAL HEALTH ANALYSIS

Create **3 presentation slides in English, 16:9**, for a data analytics competition. The slides must look premium, editorial, and executive-ready while remaining evidence-dense and easy to read.

## Global design direction

- Use a clean light background `#F8FAFC`, navy `#102A43`, teal `#0F766E`, blue `#2563EB`, amber `#D97706`, coral `#C2415B`, green `#2F855A`, and slate `#64748B`.
- Use a modern sans-serif font, strong hierarchy, generous whitespace, and restrained color.
- Use one dominant chart per slide. Charts and tables must remain editable.
- Prefer direct labels; avoid legends where possible.
- Do not use stock photos, decorative illustrations, 3D charts, pie charts, dashboard grids, or invented data.
- Add the footer navigation to every slide: `HEALTH DISTRIBUTION  |  DEMOGRAPHIC CONTEXT  |  PERSISTENCE`, highlighting the current section.
- Every slide must explicitly define its **population, analytical grain, period, threshold, and aggregation/denominator**.
- Treat all findings as descriptive associations. Do not make causal claims or use the analysis for credit approval, denial, pricing, limits, or account restrictions.

---

## SLIDE 1 — HEALTH DISTRIBUTION AND DRIVER GUARDRAIL

**Title:** Financial health clusters near the middle — apparent “drivers” require caution

**Headline:** Across the balanced panel, average customer health is **66.37**, with a relatively narrow **P10–P90 range of 61.32–71.96**.

**Primary visual:** An elegant histogram or density chart of customer-level average `financial_health_score`. Add direct markers:

- Mean: **66.37**
- Median: **66.31**
- P10: **61.32**
- P90: **71.96**

**Supporting evidence strip:** Show two clearly separated classes of candidate variables:

- **Score-adjacent:** spend-to-income ratio, credit utilization, transaction count, active days, recency, category diversity, online-spend ratio, spending volatility.
- **Transaction-derived candidates:** digital transaction share, digital-share volatility, category breadth, channel breadth, monthly-spend volatility.

Use one quantified example to explain circularity: spend-to-income has Spearman **ρ = −0.92** with health, but it may be embedded in the undisclosed score formula and therefore cannot be presented as an independent causal driver.

**Definition box:** `Population = 908 customers observed in ≥10 of 12 months in 2025; grain = one row per customer; metric = mean financial-health score across that customer’s observed months.`

**Takeaway:** The score distribution is concentrated, and strong correlations with score-adjacent variables may reflect score construction rather than independent behavior.

**Speaker note:** The source population contains 999 customers; 91 are excluded by the balanced-panel rule. No candidate behavior is validated as causal because the score formula is unavailable.

---

## SLIDE 2 — DEMOGRAPHIC CONTEXT AND SENSITIVITY

**Title:** Demographic differences exist, but the age signal changes with the grouping method

**Headline:** The youngest group has the lowest average health, while statistical evidence for age is sensitive to bin boundaries.

**Primary visual:** A horizontal dot plot of average health by the primary age cohorts, with sample sizes shown beside every label:

- **18–25:** 65.11, n=59
- **26–35:** 66.18, n=183
- **36–45:** 66.38, n=161
- **46–55:** 66.04, n=183
- **56+:** 66.92, n=315

Place a small annotation: **7 customers have missing age**.

**Evidence panel:**

- Primary age bins: **F = 2.75, p = 0.0273**
- Alternative age bins: **F = 2.04, p = 0.0868**
- Province/city, 29 eligible groups: **F = 2.28, p = 0.000196**
- Occupation: **not tested**, because only one group met the minimum sample-size rule

Optionally show the province range as a thin secondary strip: **Thái Nguyên 63.02 (n=17)** to **Hà Nội 68.06 (n=72)**. Do not imply geography causes financial health.

**Definition box:** `Population = 908 balanced-panel customers; grain = one customer; outcome = customer-level average health; inference includes only groups with n≥10; period = 2025.`

**Takeaway:** Demographics provide context for exploration, but age conclusions are sensitive to binning and province differences remain observational.

**Speaker note:** The age test is significant under the primary bins but not under the alternative bins. Present this sensitivity prominently rather than selecting only the favorable result.

---

## SLIDE 3 — STRESSED + HIGHLY ENGAGED PERSISTENCE

**Title:** 64 customers entered the stressed-and-engaged state — only 14 repeated it

**Headline:** Persistence separates a small recurring support cohort from mostly temporary episodes.

**Primary visual:** A large persistence ladder or funnel with direct labels:

- **64** customers: at least one qualifying month
- **50** customers: exactly one qualifying month
- **14** customers: at least two qualifying months
- **0** customers: qualifying in at least 50% of observed months

Do not draw the 50 and 14 as sequential subsets of each other: visually show that they partition the 64 customers into transient and repeated cases.

**Supporting December evidence strip:** Paired within-customer comparison of December with each customer’s own January–November average:

- Health delta: **−13.35 points**
- Engagement delta: **+1.61 points**
- Delta correlation: **Spearman ρ = −0.18, p = 2.08×10⁻⁸**

**Definition box:** `Qualifying customer-month = financial_health_score <40 AND engagement_score ≥70 in the same month. Population = 908 balanced-panel customers; persistence = number of qualifying months per customer in 2025.`

**Takeaway:** A single stressed month should trigger monitoring or supportive messaging; repeated status is the stronger signal for sustained assistance.

**Speaker note:** High engagement is contextual evidence, not proof of wellbeing. The December relationship is weak and associative. As a robustness note only, balanced-panel state-conditioned discretionary share is 71.7% in stressed months versus 39.0% in healthy months; keep the main 72.0% versus 38.9% comparison on the Task 1 slide to avoid duplication.

---

## Final quality check

Before finalizing, verify that all numbers are reproduced exactly, definitions are visible without speaker notes, the 50 transient and 14 repeated customers are represented as mutually exclusive parts of 64, and no correlation is described as causation.
