# Task 1 — Q2 single-slide design

## Slide title

**Annual averages hide the signal: discretionary spending rises during stressed-state months**

## Slide objective

Compare spending composition in the observed health states:

- **Stressed-state month:** health score `<40`.
- **Healthy-state month:** health score `>=80`.

Financial health is treated as a monthly state. Each customer contributes one
average ratio within each qualifying state, and a customer may appear in both
states in different months.

## Recommended layout

```text
┌────────────────────────────────────────────────────────────────────┐
│ Takeaway title                                                     │
├──────────────────────────────┬─────────────────────────────────────┤
│ 100% stacked bar:             │ Evidence panel                     │
│ Essential vs discretionary    │ group size, ratio, income pressure │
├──────────────────────────────┴─────────────────────────────────────┤
│ Interpretation: directional signal only; no causal/credit claim   │
└────────────────────────────────────────────────────────────────────┘
```

## Main chart

Use a **100% stacked bar chart**:

- Green: Essential spend.
- Orange: Discretionary spend.
- Two bars only: Stressed and Healthy.
- Label both components directly.
- Do not use a pie chart; the purpose is to compare composition.

## Data to show

| State | Essential share | Discretionary share |
|---|---:|---:|
| Stressed-state months | 28.0% | **72.0%** |
| Healthy-state months | 61.1% | **38.9%** |

Callouts:

- Discretionary-share gap: **+33.1 percentage points**
- Stressed state: `financial_health_score <40`
- Healthy state: `financial_health_score >=80`

## Evidence panel wording

**What the data says**

- Discretionary spending is much higher in stressed-state months than in
  healthy-state months.
- This is a state-linked signal rather than a permanent customer trait.

**What the data does not say**

- It does not prove financial stress causes discretionary spending.
- It does not prove that discretionary spending causes financial stress.
- It must not be used for credit approval, rejection, limit reduction, or
  account locking.

## KEY MESSAGE

**The annual customer average looks similar, but the observed stressed-state
months show a sharp shift toward discretionary spending. This is a signal to
understand the customer state, not a causal or credit-risk label.**

## Link to the next analysis

This slide creates the next question:

> Is this state-linked pattern persistent, and how should engagement be interpreted
> when wellbeing is low?

That question leads into the engagement/state analysis, where score-adjacent
variables must be checked for circularity before being called drivers.

## Data trace

- `outputs/task1/q2_health_spending_mix.csv`
- `outputs/task1/q2_essential_discretionary_by_health.png`
- `consumer_financial_health_engagement_2025.csv`
