# TEAM 4WARD — MASTER PROMPT FOR THE BI10 CASE DECK

Create a polished 22-slide English business-case deck for Team 4ward using the
attached slide specifications and evidence files.

## Business context

ITB wants to understand customer financial wellbeing, engagement, and spending
behaviour so it can provide more relevant and supportive customer journeys.
This is **not** a credit-decision, default-risk, limit-management, or account-
restriction exercise.

## Central reveal

> **Engagement is useful context, but it is not wellbeing.**

The deck must show the reveal as a progression:

1. Spending rises mainly through frequency, not ticket size.
2. Discretionary spending is much higher during stressed-state months.
3. High engagement is widespread and can coexist with low wellbeing.
4. Segmentation must combine health context, engagement, and persistence.
5. Support should be contextual, persistence-aware, voluntary, and never used
   for credit restriction.

## Team identity: 4ward

Build a recognisable visual identity called **4ward**:

- forward-looking, analytical, calm, human-centred;
- professional competition-deck style;
- serious financial-services tone, not playful or childish;
- dense but readable information design;
- consistent use of a subtle “forward” motif: directional line, arrow, or
  four-step progression;
- use four recurring visual ideas where appropriate: Evidence → State →
  Context → Action;
- never use decorative arrows that obscure data.

Recommended palette:

- deep navy: #102A43;
- 4ward teal: #0F766E;
- evidence blue: #2563EB;
- caution amber: #D97706;
- stressed coral: #C2415B;
- healthy green: #2F855A;
- neutral slate: #64748B;
- warm off-white background: #F8FAFC.

Use high contrast and accessible typography. Prefer one clean sans-serif family,
large takeaway title, concise intro sentence, compact charts, and a strong
bottom navigation bar.

## Mandatory slide architecture

Every analytical slide must follow:

1. **Title** — answer the question, not just name the topic.
2. **Intro/summary line** — one sentence explaining why the slide matters.
3. **Analysis content** — one main chart/table plus only necessary evidence.
4. **Key message** — visually dominant conclusion at the bottom or upper-right.

Do not write “Speaker takeaway”. Replace it with a prominent box labelled
**KEY MESSAGE** or simply a bold conclusion sentence.

## Navigation bar

Place the navigation bar at the **bottom of every slide**, never at the top:

`SPENDING LANDSCAPE  |  FINANCIAL HEALTH  |  ENGAGEMENT  |  CUSTOMER STATES  |  ACTION PLAN`

Highlight the active section in 4ward teal or navy. Use the same position,
height, typography, and spacing on every slide.

## Evidence and methodology rules

- Use only the supplied evidence files.
- Do not invent numbers, segments, p-values, charts, or business assumptions.
- If a statement is exploratory, label it **Exploratory signal** in muted amber.
- If a number is a business assumption, label it **ASSUMPTION**.
- Use customer-level grain for customer comparisons.
- Never treat repeated customer-month rows as independent customers.
- Fixed thresholds:
  - stressed: financial health `<40`;
  - healthy: financial health `>=80`;
  - high engagement: engagement `>=70`;
  - low engagement: engagement `<=30`;
  - balanced panel: at least `10/12` observed months.
- The primary Task 1/2 Q2 result is state-conditioned discretionary share:
  stressed-state **72.0%** versus healthy-state **38.9%**.
- The full-period comparison **51.8% versus 50.4%** is sensitivity/context,
  not the headline result.
- Q3 digital share means `online_transaction_flag = 1`, not automatically all
  non-POS channels.
- Never use `financial_health_score` to approve, deny, price, limit, or restrict
  credit or account access.
- Never write causal language such as “caused”, “drives”, or “prevents” unless
  a valid causal design exists. Use “associated with”, “co-occurs with”, or
  “is consistent with”.

## Task 4 scope

Task 4 is the required **customer segmentation** stage. Use the completed
customer-level K-Means model from `outputs/task4/` as the primary segmentation.
The validated solution has three business-labelled behavioural segments and
100% balanced-panel coverage. Show model selection (`k=2..6`), seed stability,
segment profiles, and the separate wellbeing/persistence overlay. Do not present
the overlay as a conventional 2x2 because customers can move between monthly
states. Any lead-lag analysis is supporting evidence or appendix material.

## Output requirements

Create exactly 22 slides. Keep charts readable at 16:9. Use English slide text.
Use Vietnamese category/province names exactly as shown in the evidence files,
with short English explanations where useful.

The final deck should feel like one coherent 4ward argument, not five unrelated
analysis reports.
