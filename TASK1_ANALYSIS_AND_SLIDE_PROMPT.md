# TASK 1 — ANALYSIS AND SLIDE PROMPT

## Q1 — Peak spending

December recorded the highest spending at **488.0bn VND**, or **15.0%** of
annual spend. February was lowest at **174.4bn VND**, or **5.4%**.

The peak was frequency-led:

- Transactions: **280,598 vs 97,657**, up **187.3%**.
- Active customers: **918 vs 919**, down **0.1%**.
- Transactions per active customer: **305.7 vs 106.3**, up **187.6%**.
- Average ticket: **1.739m vs 1.785m VND**, down **2.6%**.

December therefore reflects more frequent purchases by the existing active
customer base. The increase appeared across every weekday and was not explained
by one category or a larger average purchase.

**Primary definition:** Monthly transaction totals for calendar year 2025;
February and December are compared as the minimum and maximum spending months.

## Q2 — Spending composition by financial-health state

Discretionary spending represented **72.0%** of spend during stressed-state
months and **38.9%** during healthy-state months. Essential shares were
**28.0%** and **61.1%**, respectively.

**Primary definition:** Financial health is treated as a monthly state:

- Stressed-state month: `financial_health_score < 40`.
- Healthy-state month: `financial_health_score >= 80`.
- For each customer, spending mix is averaged across months in the qualifying
  state. Customer averages are then averaged equally within each state.
- A customer may contribute to both states in different months. The analysis
  does not treat financial health as a permanent annual customer label.

The result means spending composition changes sharply when customers are
observed in different health states. It does not establish that discretionary
spending causes stress.

Alternative annual averages and the non-overlap sensitivity belong in the
appendix, not on the main slide.

## Q3 — Regional digital adoption

The national digital transaction share is **21.3%**, using
`online_transaction_flag = 1`.

| Province | Total spend | POS | Digital | Other/QR | Digital gap |
|---|---:|---:|---:|---:|---:|
| Đồng Nai | 183.1bn VND | 59.3% | 20.9% | 19.8% | -0.46 pp |
| Hà Nội | 267.3bn VND | 59.1% | 21.0% | 19.9% | -0.33 pp |

The two high-spend locations have nearly identical channel structures and only
small digital gaps. The stronger insight is therefore **KPI-definition
sensitivity**, not evidence of a major regional adoption problem. QR represents
about one-fifth of transactions but is not classified as online by the supplied
flag. POS must be calculated directly rather than as `1 - digital share`.

**Primary definition:** Digital means `online_transaction_flag = 1`; high-spend
provinces are those in the top quartile of total spend.

## Q4 — Category frequency versus value

| Leader | Category | Result | Average ticket |
|---|---|---:|---:|
| Transaction count | Xăng dầu và di chuyển | 188,029 transactions, 10.2% | 1.587m VND |
| Total spend | Siêu thị và tạp hóa tại cửa hàng | 513.8bn VND, 15.8% | 2.916m VND |

The value leader’s average ticket is approximately **84% higher**. Fuel and
mobility generate frequent, lower-value transactions associated with routine
usage. In-store supermarket and grocery purchases occur at a higher average
value per transaction, allowing the category to lead total spend without
leading transaction frequency.

**Primary definition:** Frequency uses unique transaction count; value uses
total VND spend; average ticket equals total category spend divided by category
transaction count.

## Q5 — Age, frequency, and financial health

The **18–25** cohort has the lowest average financial-health score among the
high-frequency age cohorts:

- Customers: **77**.
- Transactions per customer-month: **164.07**.
- Average financial-health score: **65.12**.
- Essential-spend ratio: **31.8%**.
- Spend-to-income ratio: **0.684**.

Other cohorts record essential-spend ratios of **45.9%–47.6%** and
spend-to-income ratios of **0.680–0.706**. The distinctive 18–25 signal is the
much lower essential-spend share. Its spend-to-income ratio remains within the
range observed for other cohorts.

**Primary definition:** A high-frequency cohort has average monthly transactions
at or above **164.1**, the median of the five age-cohort averages. This is a
cohort-level definition, not a threshold applied to individual customers.

The comparison is descriptive and does not show that transaction frequency or
age causes lower financial health.

---

## PROMPT FOR CHATGPT SLIDE CREATION

```text
Create exactly five English 16:9 slides for Task 1 of the Team 4ward BI10 case.
The audience is a business intelligence competition jury. Use a premium,
professional financial-services style that remains information-rich and easy to
read.

VISUAL SYSTEM

- Background: warm off-white #F8FAFC.
- Primary text: deep navy #102A43.
- Accent: Team 4ward teal #0F766E.
- Evidence: blue #2563EB.
- Stressed state: coral #C2415B.
- Healthy state: green #2F855A.
- Caution or methodology: amber #D97706.
- Use one modern sans-serif font, at least 32 pt titles and 17 pt body text.
- Use a flat editorial layout, not a dashboard grid.
- One main editable chart per slide, direct labels, a compact definition note,
  and one dominant KEY MESSAGE.
- Avoid gradients, 3D charts, pie charts, generic stock photos, decorative icons,
  unsupported causal claims, and credit-risk language.

On every slide, state the population, grain, period, threshold, and denominator
needed to interpret the headline number. Show one primary estimand only.
Sensitivity checks belong in speaker notes or the appendix.

SLIDE 1 — PEAK SPENDING

Title: “December spending peaked because existing customers transacted more often”

Use a monthly spending column chart and a December-versus-February mechanism
comparison.

- December: 488.0bn VND, 15.0% of annual spend, 280,598 transactions.
- February: 174.4bn VND, 5.4%, 97,657 transactions.
- Active customers: 918 vs 919, -0.1%.
- Transactions per active customer: 305.7 vs 106.3, +187.6%.
- Average ticket: 1.739m vs 1.785m VND, -2.6%.

Definition note: “Calendar-year monthly totals; February and December are the
minimum and maximum spending months.”

KEY MESSAGE: “The peak came from purchase frequency within the existing active customer base.”

SLIDE 2 — SPENDING MIX BY HEALTH STATE

Title: “Discretionary share rises sharply during financially stressed months”

Use two 100% stacked bars:

- Stressed-state months: 72.0% discretionary, 28.0% essential.
- Healthy-state months: 38.9% discretionary, 61.1% essential.

Definition note, displayed prominently:
“Financial health is a monthly state: stressed <40; healthy >=80. For each
customer, spending mix is averaged across qualifying months, then customer
averages are averaged equally within each state. Customers may appear in both
states in different months.”

Do not show 51.8% vs 50.4% or 70.4% vs 39.1% on this slide.

KEY MESSAGE: “State-conditioned analysis reveals a spending-mix difference hidden by annual averages.”

SLIDE 3 — REGIONAL DIGITAL ADOPTION

Title: “The regional digital gap is small; KPI definition is the larger issue”

Use two 100% stacked channel bars and a national digital benchmark of 21.3%.

- Đồng Nai: 183.1bn VND total spend; POS 59.3%; digital 20.9%; other/QR 19.8%; digital gap -0.46 pp.
- Hà Nội: 267.3bn VND total spend; POS 59.1%; digital 21.0%; other/QR 19.9%; digital gap -0.33 pp.

Definition note: “Digital = online_transaction_flag = 1. High-spend province =
top quartile by total spend. POS is calculated directly. Other is primarily QR.”

KEY MESSAGE: “Both locations closely match the national channel mix; the result
does not support a large regional digital-adoption problem.”

SLIDE 4 — CATEGORY ECONOMICS

Title: “Frequent usage and high spending come from different category economics”

Use a two-category comparison:

- Xăng dầu và di chuyển: 188,029 transactions, 10.2% of transactions, 1.587m VND average ticket.
- Siêu thị và tạp hóa tại cửa hàng: 513.8bn VND, 15.8% of spend, 2.916m VND average ticket.
- The value leader’s average ticket is approximately 84% higher.

Definition note: “Frequency = unique transaction count. Value = total VND spend.
Average ticket = category spend divided by category transactions.”

KEY MESSAGE: “Fuel and mobility reflect frequent lower-value usage; supermarket
and grocery purchases create more value per transaction.”

SLIDE 5 — AGE, FREQUENCY, AND HEALTH

Title: “The 18–25 high-frequency cohort shows the lowest health score”

Use a five-cohort comparison of transaction frequency and health. Include a
small comparison of essential share and spend-to-income ratio.

- 18–25: 77 customers; frequency 164.07; health 65.12; essential 31.8%; spend-to-income 0.684.
- Other cohorts: essential 45.9%–47.6%; spend-to-income 0.680–0.706.

Definition note, displayed prominently:
“High-frequency cohort = age cohort with average monthly transactions at or
above 164.1, the median of the five cohort averages. This is not an individual
customer threshold.”

KEY MESSAGE: “The clearest 18–25 difference is a lower essential-spend share;
its spend-to-income ratio remains within the range of other cohorts.”

Apply a consistent bottom navigation across all five slides. Verify every number
against the attached evidence and keep all charts editable.
```
