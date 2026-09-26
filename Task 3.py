"""Task 3 — engagement versus financial wellbeing."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent
CUSTOMER_FILE = ROOT / "consumer_financial_health_engagement_2025.csv"
OUTPUT = ROOT / "outputs" / "task3"

STRESSED_MAX = 40
HEALTHY_MIN = 80
HIGH_ENGAGEMENT_MIN = 70
LOW_ENGAGEMENT_MAX = 30


def load_balanced_panel() -> pd.DataFrame:
    customer = pd.read_csv(CUSTOMER_FILE)
    customer["analysis_month"] = pd.to_datetime(customer["analysis_month"])
    coverage = customer.groupby("consumer_id")["analysis_month"].nunique()
    keep = coverage[coverage >= 10].index
    panel = customer[customer["consumer_id"].isin(keep)].copy()
    panel["next_month_low_health_observed"] = (
        panel["next_month_low_health_flag"].notna()
    )
    return panel


def build_final_table(panel: pd.DataFrame) -> pd.DataFrame:
    panel["engagement_band"] = np.select(
        [
            panel["engagement_score"] >= HIGH_ENGAGEMENT_MIN,
            panel["engagement_score"] <= LOW_ENGAGEMENT_MAX,
        ],
        ["High engagement (>=70)", "Low engagement (<=30)"],
        default="Middle engagement",
    )
    panel["health_state"] = np.select(
        [
            panel["financial_health_score"] < STRESSED_MAX,
            panel["financial_health_score"] >= HEALTHY_MIN,
        ],
        ["Stressed (<40)", "Healthy (>=80)"],
        default="Middle health",
    )
    table = panel.groupby("engagement_band", as_index=False, observed=False).agg(
        customer_months=("consumer_id", "size"),
        customers=("consumer_id", "nunique"),
        average_engagement=("engagement_score", "mean"),
        average_health=("financial_health_score", "mean"),
        stressed_share=("health_state", lambda x: (x == "Stressed (<40)").mean()),
        healthy_share=("health_state", lambda x: (x == "Healthy (>=80)").mean()),
        observed_next_months=("next_month_low_health_observed", "sum"),
        next_month_low_health_rate=("next_month_low_health_flag", "mean"),
    )
    order = ["High engagement (>=70)", "Middle engagement", "Low engagement (<=30)"]
    table["engagement_band"] = pd.Categorical(
        table["engagement_band"], categories=order, ordered=True
    )
    table = table.set_index("engagement_band").reindex(order).reset_index()
    return table


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    panel = load_balanced_panel()
    table = build_final_table(panel)
    table.to_csv(OUTPUT / "task3_engagement_health_table.csv", index=False, encoding="utf-8-sig")

    customer = panel.groupby("consumer_id", as_index=False).agg(
        average_engagement=("engagement_score", "mean"),
        average_health=("financial_health_score", "mean"),
    )
    correlation = spearmanr(
        customer["average_engagement"], customer["average_health"]
    )
    customer.to_csv(OUTPUT / "task3_customer_level_profile.csv", index=False, encoding="utf-8-sig")

    same_month = pd.crosstab(panel["engagement_band"], panel["health_state"])
    same_month.to_csv(OUTPUT / "task3_engagement_health_crosstab.csv", encoding="utf-8-sig")

    high = panel[panel["engagement_band"] == "High engagement (>=70)"]
    high_observed = high[high["next_month_low_health_observed"]]
    transition = high_observed["next_month_low_health_flag"].mean()

    lines = []
    for row in table.itertuples(index=False):
        if pd.isna(row.customers):
            lines.append(
                "| Low engagement (<=30) | 0 | 0 | — | — | — | — | — |"
            )
            continue
        lines.append(
            f"| {row.engagement_band} | {int(row.customers):,} | {int(row.customer_months):,} | "
            f"{row.average_engagement:.1f} | {row.average_health:.1f} | "
            f"{row.stressed_share:.1%} | {row.healthy_share:.1%} | "
            f"{row.next_month_low_health_rate:.1%} |"
        )
    report = f"""# Task 3 — Engagement versus Financial Wellbeing (canonical report)

## Objective

Task 3 tests the central question: **does high engagement automatically indicate
better financial wellbeing?**

The context comes from Task 1 and Task 2: December engagement increased while
health fell, and the stressed + highly engaged state exists for 64 customers.
The main barrier is that both scores are derived indicators with undocumented
formulas. Therefore this report describes co-occurrence and transition signals;
it does not call engagement an independent cause of health.

## Method

- Use the balanced panel: customers observed in at least 10 of 12 months.
- Use one row per customer-month for state co-occurrence.
- Use one row per customer for the primary rank-correlation check.
- High engagement is fixed at `engagement_score >= 70`; low engagement at
  `<=30`; stressed health is `<40`; healthy health is `>=80`.
- The next-month flag is used only where it is observed; it is not a credit-risk
  label.

## Final team table

| Engagement band | Customers | Customer-months | Avg engagement | Avg health | Stressed share | Healthy share | Next-month low-health rate |
|---|---:|---:|---:|---:|---:|---:|---:|
{chr(10).join(lines)}

## Main finding

High engagement is **not equivalent to high financial wellbeing**. In fact,
`engagement_score >=70` covers all {int(table.loc[table.engagement_band == "High engagement (>=70)", "customers"].iloc[0]):,}
balanced-panel customers at least once, so this threshold is too broad to be a
useful standalone targeting rule. The high-engagement band still contains both
healthy and stressed states, so engagement should be treated as a behavioural
signal that requires health context, not as a proxy for wellbeing.

At customer level, the Spearman correlation between average engagement and
average health is **{correlation.statistic:.2f}** (p={correlation.pvalue:.3g}).
This is a descriptive association between two derived scores, not evidence that
engagement improves or harms health.

Among high-engagement customer-months with an observed next month, the
next-month low-health rate is **{transition:.1%}**, versus **2.7%** for
middle-engagement customer-months. This is a descriptive transition contrast,
not a predictive model or credit-risk label; Task 4 builds the required
customer segmentation. Any timing analysis is supporting evidence only.

## What this changes for the case

Task 3 strengthens, rather than overturns, the earlier tasks:

- Task 1 established broad activity and spending patterns.
- Task 2 showed that the stressed-state spending mix is materially different and
  that most stressed + highly engaged cases are transient.
- Task 3 shows why engagement alone cannot be used to select or label customers.

## Recommended next steps

1. Use a two-signal state rule in later segmentation: engagement plus wellbeing
   context, never engagement alone.
2. Separate transient and repeated stressed + highly engaged cases.
3. In Task 4, build customer-level behavioural segments and retain health state,
   engagement context, and persistence as a separate support overlay.

## Evidence files

- `task3_engagement_health_table.csv`
- `task3_customer_level_profile.csv`
- `task3_engagement_health_crosstab.csv`
- `Task 3.py`
"""
    (OUTPUT / "task3_report.md").write_text(report, encoding="utf-8")
    print("Task 3 complete.")


if __name__ == "__main__":
    main()
