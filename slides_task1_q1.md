# Task 1 — Q1 single-slide design

## Slide title

**December spending peaked because existing customers transacted more often — not because more customers joined or ticket size increased**

## Slide objective

Answer the official Q1 question in one dense competition-style slide:

1. Which month is the peak and which is the trough?
2. How much does each contribute to annual spend?
3. Is the peak caused by more active customers, more transactions per customer,
   or higher ticket size?
4. What does this reveal about consumer spending behaviour?

## Recommended layout

Use a 16:9 slide with four zones:

```text
┌────────────────────────────────────────────────────────────────────┐
│ Takeaway title                                                     │
├──────────────────────────────┬─────────────────────────────────────┤
│ Main chart: monthly spend    │ Mechanism panel: Dec vs Feb         │
│ Jan–Dec bars                 │ active customers / txn per customer │
│ Dec and Feb highlighted      │ / average ticket                    │
├──────────────────────────────┴─────────────────────────────────────┤
│ Supporting evidence strip: all-week uplift | category mix stable  │
│ | overnight ticket signal is unresolved, not used as main claim   │
└────────────────────────────────────────────────────────────────────┘
```

## Main chart

### Chart

**Monthly total spending, January–December 2025**

- Use vertical bars.
- Grey bars: January–November.
- Dark blue bar: December.
- Orange outline/bar: February.
- Label only December and February directly to avoid clutter.
- Add a thin annotation above December: `15.0% of annual spend`.
- Add a thin annotation above February: `5.4% of annual spend`.
- Y-axis: `Total spend (VND bn)`.

### Main chart data

| Month | Total spend | Share of annual spend | Transactions |
|---|---:|---:|---:|
| December | 488.0bn VND | 15.0% | 280,598 |
| February | 174.4bn VND | 5.4% | 97,657 |

## Mechanism panel

Use a compact Dec-versus-Feb table or three horizontal dumbbell bars. Do not use
a pie chart.

| Driver | February | December | Change |
|---|---:|---:|---:|
| Active customers | 919 | 918 | −0.1% |
| Transactions / active customer | 106.3 | 305.7 | **+187.6%** |
| Average ticket | 1.785m | 1.739m | **−2.6%** |

Use bold colour only for the decisive row:

> **The peak is an intensive-margin effect: the same customer base transacted
> much more frequently.**

## Supporting evidence strip

Include three short evidence blocks, not three additional charts:

### 1. Broad across the week

`December transactions were higher than the same weekday outside December on
every weekday: +74.5% to +126.9%.`

This supports a broad-based increase rather than a Saturday/Sunday-only effect.

### 2. No single category explains the peak

`Largest December category-share shift vs the other 11 months: 0.61 pp.`

This means December is not explained by one category taking over. Do not use the
old `0.17 pp` number unless its baseline is explicitly documented and reproduced.

### 3. Overnight signal — exploratory only

`00:00–03:59 average ticket: +13.7% vs 04:00–23:59; recurring-payment share:
2.7% vs 5.2%.`

Put this in a small grey “exploratory signal” box. It is interesting but not part
of the main December explanation, and it must not be labelled automatic payment.

## KEY MESSAGE

**December was a broad-based frequency surge among the existing customer base:
customers made almost three times as many transactions per active customer,
while ticket size slightly decreased.**

## What not to put on this slide

- Do not say “ITB became the default payment method”; the dataset only records
  ITB transactions and has no wallet-share denominator.
- Do not say “holiday spending caused financial pressure”; that requires later
  customer-level temporal validation.
- Do not say “overnight transactions are recurring/automatic”; recurring share is
  lower overnight.
- Do not show all 14 categories; the category-mix statement is enough for Q1.
- Do not show p-values for the descriptive peak comparison; it is a complete
  population-year description, not a sampled experiment.

## Data trace

- `outputs/task1/q1_monthly_spending.csv`
- `outputs/task1/q1_december_weekday_check.csv`
- `outputs/task1/q1_december_category_mix_check.csv`
- `outputs/task1/q1_hourly_pattern_check.csv`
- `outputs/task1/q1_overnight_channel_check.csv`
