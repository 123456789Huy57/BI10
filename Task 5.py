"""Task 5 — supportive, state-based intervention design."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
CUSTOMER_FILE = ROOT / "consumer_financial_health_engagement_2025.csv"
OUTPUT = ROOT / "outputs" / "task5"
SEGMENT_FILE = ROOT / "outputs" / "task4" / "task4_customer_segmentation.csv"

STRESSED_MAX = 40
HEALTHY_MIN = 80
HIGH_ENGAGEMENT_MIN = 70
MIN_MONTHS = 10


def load_panel() -> pd.DataFrame:
    d = pd.read_csv(CUSTOMER_FILE)
    d["analysis_month"] = pd.to_datetime(d["analysis_month"])
    coverage = d.groupby("consumer_id")["analysis_month"].nunique()
    keep = coverage[coverage >= MIN_MONTHS].index
    d = d[d["consumer_id"].isin(keep)].copy()
    d = d.sort_values(["consumer_id", "analysis_month"])
    d["stressed"] = d["financial_health_score"] < STRESSED_MAX
    d["healthy"] = d["financial_health_score"] >= HEALTHY_MIN
    d["highly_engaged"] = d["engagement_score"] >= HIGH_ENGAGEMENT_MIN
    d["stressed_highly_engaged"] = d["stressed"] & d["highly_engaged"]
    d["next_month_date"] = d.groupby("consumer_id")["analysis_month"].shift(-1)
    d["next_health"] = d.groupby("consumer_id")["financial_health_score"].shift(-1)
    d["next_engagement"] = d.groupby("consumer_id")["engagement_score"].shift(-1)
    gap = (d["next_month_date"] - d["analysis_month"]).dt.days
    d["valid_next_month"] = gap.isin([28, 29, 30, 31]) & d["next_health"].notna()
    d["next_health_delta"] = d["next_health"] - d["financial_health_score"]
    return d


def assign_tiers(panel: pd.DataFrame) -> pd.DataFrame:
    counts = panel.groupby("consumer_id").agg(
        observed_months=("analysis_month", "nunique"),
        stressed_months=("stressed", "sum"),
        healthy_months=("healthy", "sum"),
        highly_engaged_months=("highly_engaged", "sum"),
        stressed_highly_engaged_months=("stressed_highly_engaged", "sum"),
    )
    # Every retained customer has at least one high-engagement month in this
    # source, so these four mutually exclusive states cover the panel.
    counts["support_tier"] = np.select(
        [
            counts["stressed_highly_engaged_months"] >= 2,
            counts["stressed_highly_engaged_months"] == 1,
            (counts["stressed_months"] >= 1)
            & (counts["stressed_highly_engaged_months"] == 0),
        ],
        [
            "Repeated stressed + highly engaged",
            "Transient stressed + highly engaged",
            "Stressed, non-high engagement",
        ],
        default="Middle/healthy engaged",
    )
    counts["joint_share"] = (
        counts["stressed_highly_engaged_months"] / counts["observed_months"]
    )
    result = panel.merge(counts.reset_index(), on="consumer_id", validate="many_to_one")
    if SEGMENT_FILE.exists():
        segments = pd.read_csv(
            SEGMENT_FILE,
            usecols=["consumer_id", "cluster_id", "business_segment", "rule_segment"],
        )
        result = result.merge(
            segments, on="consumer_id", how="left", validate="many_to_one"
        )
    else:
        result["cluster_id"] = np.nan
        result["business_segment"] = "Unavailable — run Task 4 first"
        result["rule_segment"] = "Unavailable — run Task 4 first"
    return result


def build_evidence(panel: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    order = [
        "Repeated stressed + highly engaged",
        "Transient stressed + highly engaged",
        "Stressed, non-high engagement",
        "Middle/healthy engaged",
    ]
    panel["support_tier"] = pd.Categorical(
        panel["support_tier"], categories=order, ordered=True
    )
    summary = panel.groupby("support_tier", observed=False).agg(
        customers=("consumer_id", "nunique"),
        customer_months=("consumer_id", "size"),
        mean_observed_months=("observed_months", "mean"),
        mean_stressed_months=("stressed_months", "mean"),
        mean_highly_engaged_months=("highly_engaged_months", "mean"),
        mean_joint_months=("stressed_highly_engaged_months", "mean"),
        median_joint_months=("stressed_highly_engaged_months", "median"),
        joint_customer_month_share=("stressed_highly_engaged", "mean"),
        avg_engagement=("engagement_score", "mean"),
        avg_health=("financial_health_score", "mean"),
        stressed_month_share=("stressed", "mean"),
        healthy_month_share=("healthy", "mean"),
        avg_discretionary_share=("discretionary_spend_ratio", "mean"),
        avg_spend_to_income=("spend_to_income_ratio", "mean"),
        next_month_low_health_rate=("next_month_low_health_flag", "mean"),
        next_month_pairs=("valid_next_month", "sum"),
        mean_next_health_delta=("next_health_delta", "mean"),
        median_next_health_delta=("next_health_delta", "median"),
    ).reset_index()
    customer = panel.groupby(
        ["consumer_id", "support_tier"], observed=True
    ).agg(
        cluster_id=("cluster_id", "first"),
        business_segment=("business_segment", "first"),
        support_state_overlay=("rule_segment", "first"),
        observed_months=("observed_months", "first"),
        stressed_months=("stressed_months", "first"),
        highly_engaged_months=("highly_engaged_months", "first"),
        stressed_highly_engaged_months=("stressed_highly_engaged_months", "first"),
        joint_share=("joint_share", "first"),
        mean_engagement=("engagement_score", "mean"),
        mean_health=("financial_health_score", "mean"),
        mean_discretionary_share=("discretionary_spend_ratio", "mean"),
        mean_spend_to_income=("spend_to_income_ratio", "mean"),
        next_month_low_health_rate=("next_month_low_health_flag", "mean"),
        mean_next_health_delta=("next_health_delta", "mean"),
    ).reset_index()
    summary.to_csv(OUTPUT / "task5_final_team_table.csv", index=False, encoding="utf-8-sig")
    customer.to_csv(OUTPUT / "task5_customer_tiers.csv", index=False, encoding="utf-8-sig")
    pd.crosstab(
        customer["business_segment"],
        customer["support_tier"],
        margins=True,
        margins_name="Total",
    ).to_csv(OUTPUT / "task5_segment_support_overlay.csv", encoding="utf-8-sig")
    return summary, customer


def write_report(summary: pd.DataFrame, customer: pd.DataFrame, panel: pd.DataFrame) -> None:
    intervention = {
        "Repeated stressed + highly engaged": (
            "Offer proactive, opt-in human support: a spending review, payment "
            "calendar, and budgeting/referral resources; check in without changing "
            "credit terms."
        ),
        "Transient stressed + highly engaged": (
            "Offer a low-friction in-app check-in, short budgeting prompt, and "
            "self-service payment-calendar resources; avoid escalation from one month."
        ),
        "Stressed, non-high engagement": (
            "Offer accessible financial-wellbeing education and optional outreach "
            "through more than one channel; do not infer disengagement or risk intent."
        ),
        "Middle/healthy engaged": (
            "Provide preventive education, transparent spend summaries, and opt-in "
            "wellbeing tools; avoid unnecessary intervention."
        ),
    }
    lines = []
    for row in summary.itertuples(index=False):
        lines.append(
            f"| {row.support_tier} | {int(row.customers):,} | {int(row.customer_months):,} | "
            f"{row.mean_joint_months:.2f} | {row.median_joint_months:.0f} | "
            f"{row.joint_customer_month_share:.1%} | {row.avg_discretionary_share:.1%} | "
            f"{row.next_month_low_health_rate:.1%} |"
        )
    total = int(customer["consumer_id"].nunique())
    repeated = int(customer["support_tier"].eq("Repeated stressed + highly engaged").sum())
    transient = int(customer["support_tier"].eq("Transient stressed + highly engaged").sum())
    report = f"""# Task 5 — Supportive customer-state interventions (canonical report)

## Objective

Translate the evidence from Tasks 2–4 into supportive, testable intervention
tiers. This is a wellbeing-support design, **not a credit decision or risk
classification**. `financial_health_score` is used only to describe the
pre-specified wellbeing state; it must not be used to approve, deny, price, or
restrict credit.

## Method and evidence

- Balanced panel: customers observed in at least 10 of 12 months ({total:,} retained).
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
{chr(10).join(lines)}

The panel contains **{repeated:,} repeated** and **{transient:,} transient**
stressed + highly engaged customers. The repeated group is a small, persistent
support priority; the transient group should receive lighter-touch support.
The table is descriptive and should not be read as evidence that engagement
causes stress or that any state predicts default.

## Recommended supportive interventions

| Support state | Recommended intervention |
|---|---|
{chr(10).join(f"| {k} | {v} |" for k, v in intervention.items())}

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
"""
    (OUTPUT / "task5_report.md").write_text(report, encoding="utf-8")


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    panel = assign_tiers(load_panel())
    summary, customer = build_evidence(panel)
    write_report(summary, customer, panel)
    print(f"Task 5 complete: {customer.consumer_id.nunique():,} customers, {len(summary)} tiers.")


if __name__ == "__main__":
    main()
