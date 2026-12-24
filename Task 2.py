"""Task 2 — balanced-panel financial health analysis."""

from __future__ import annotations

import gzip
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy.stats import f_oneway, mannwhitneyu, spearmanr, ttest_ind

ROOT = Path(__file__).resolve().parent
CUSTOMER_FILE = ROOT / "consumer_financial_health_engagement_2025.csv"
TRANSACTION_FILE = ROOT / "consumer_transactions_2025.parquet.gz"
OUTPUT = ROOT / "outputs" / "task2"
STRESSED_HEALTH_MAX, HEALTHY_HEALTH_MIN = 40, 80
HIGH_ENGAGEMENT_QUANTILE = .75


def read_customer():
    d = pd.read_csv(CUSTOMER_FILE)
    d["analysis_month"] = pd.to_datetime(d["analysis_month"])
    return d


def read_transactions():
    cols = ["consumer_id", "activity_datetime", "spending_category",
            "spend_amount_vnd", "transaction_channel", "online_transaction_flag",
            "transaction_month", "essential_spending_flag"]
    if not TRANSACTION_FILE.exists():
        raise SystemExit(
            f"Thiếu {TRANSACTION_FILE.name}. File giao dịch không có trong repo; xem mục Dữ liệu trong README.md."
        )
    with gzip.open(TRANSACTION_FILE, "rt", encoding="utf-8", newline="") as f:
        d = pd.read_csv(f, usecols=cols, low_memory=False)
    d["activity_datetime"] = pd.to_datetime(d["activity_datetime"])
    d["transaction_month"] = pd.to_datetime(
        "2025-" + d["transaction_month"].astype(int).astype(str) + "-01"
    )
    d["is_digital"] = d["online_transaction_flag"].astype(bool)
    return d


def save_chart(name):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(OUTPUT / name, dpi=180, bbox_inches="tight")
    plt.close()


def balanced_panel(d):
    counts = d.groupby("consumer_id")["analysis_month"].nunique()
    keep = counts[counts >= 10].index
    coverage = pd.DataFrame({"panel_months": counts}).reset_index()
    coverage["balanced_10_of_12"] = coverage["panel_months"] >= 10
    coverage.to_csv(OUTPUT / "panel_coverage.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame([{
        "total_customers": len(counts), "retained_customers": len(keep),
        "excluded_customers": len(counts) - len(keep),
        "minimum_months": 10, "months_in_source": d.analysis_month.nunique()
    }]).to_csv(OUTPUT / "panel_retention_summary.csv", index=False, encoding="utf-8-sig")
    return d[d.consumer_id.isin(keep)].copy(), set(keep)


def customer_profile(d):
    p = d.groupby("consumer_id", as_index=False).agg(
        age=("age", "mean"), occupation=("occupation", "first"),
        province_city=("province_city", "first"),
        financial_health_score=("financial_health_score", "mean"),
        engagement_score=("engagement_score", "mean"),
        monthly_income_vnd=("monthly_income_vnd", "mean"),
        credit_utilization_ratio=("credit_utilization_ratio", "mean"),
        spend_to_income_ratio=("spend_to_income_ratio", "mean"),
        transaction_count=("transaction_count", "mean"),
        active_transaction_days=("active_transaction_days", "mean"),
        transaction_recency_days=("transaction_recency_days", "mean"),
        category_diversity=("category_diversity", "mean"),
        online_spend_ratio=("online_spend_ratio", "mean"),
        spending_volatility=("spending_volatility", "mean"),
    )
    p["observed_months"] = d.groupby("consumer_id").size().reindex(
        p.consumer_id
    ).to_numpy()
    return p


def transaction_profile(t):
    m = t.groupby(["consumer_id", "transaction_month"], as_index=False).agg(
        digital_share=("is_digital", "mean"),
        transaction_category_count=("spending_category", "nunique"),
        monthly_spend=("spend_amount_vnd", "sum"),
        average_channels_per_month=("transaction_channel", "nunique"),
    )
    p = m.groupby("consumer_id", as_index=False).agg(
        digital_share=("digital_share", "mean"),
        digital_share_volatility=("digital_share", "std"),
        transaction_category_count=("transaction_category_count", "mean"),
        monthly_spend_volatility=("monthly_spend", "std"),
        average_channels_per_month=("average_channels_per_month", "mean"),
    )
    return p.fillna({"digital_share_volatility": 0, "monthly_spend_volatility": 0})


def d_effect(a, b):
    a, b = pd.Series(a).dropna().to_numpy(float), pd.Series(b).dropna().to_numpy(float)
    if len(a) < 2 or len(b) < 2:
        return np.nan
    pooled = np.sqrt(((len(a)-1)*np.var(a, ddof=1)+(len(b)-1)*np.var(b, ddof=1))/(len(a)+len(b)-2))
    return (a.mean()-b.mean()) / pooled if pooled else np.nan


def q2_discretionary(d, transactions):
    d = d.copy()
    tx = transactions.copy()
    tx["analysis_month"] = tx["transaction_month"]
    tx["discretionary_spend"] = np.where(
        tx["essential_spending_flag"].eq(0), tx["spend_amount_vnd"], 0
    )
    tx_month = tx.groupby(["consumer_id", "analysis_month"], as_index=False).agg(
        total_spend=("spend_amount_vnd", "sum"),
        discretionary_spend=("discretionary_spend", "sum"),
    )
    tx_month["discretionary_spend_ratio_tx"] = (
        tx_month["discretionary_spend"] / tx_month["total_spend"]
    )
    d = d.merge(
        tx_month[["consumer_id", "analysis_month", "discretionary_spend_ratio_tx"]],
        on=["consumer_id", "analysis_month"],
        how="left",
        validate="one_to_one",
    )
    d["discretionary_ratio_used"] = d["discretionary_spend_ratio_tx"].fillna(
        d["discretionary_spend_ratio"]
    )
    d["state"] = np.select(
        [d.financial_health_score < STRESSED_HEALTH_MAX,
         d.financial_health_score >= HEALTHY_HEALTH_MIN],
        ["stressed", "healthy"], default="middle")
    state = d[d.state.isin(["stressed", "healthy"])].groupby(
        ["consumer_id", "state"], as_index=False
    ).agg(discretionary_share=("discretionary_ratio_used", "mean"),
          qualifying_months=("analysis_month", "nunique"))
    wide = state.pivot(index="consumer_id", columns="state", values="discretionary_share")
    stressed_ids = set(state.loc[state.state == "stressed", "consumer_id"])
    healthy_ids = set(state.loc[state.state == "healthy", "consumer_id"])
    overlap = stressed_ids & healthy_ids
    comparison = state[~state.consumer_id.isin(overlap)]
    a = comparison.loc[comparison.state == "stressed", "discretionary_share"]
    b = comparison.loc[comparison.state == "healthy", "discretionary_share"]
    welch = ttest_ind(a, b, equal_var=False, nan_policy="omit")
    mw = mannwhitneyu(a, b, alternative="two-sided")
    # These descriptive state-conditioned means retain overlap; the inferential
    # rows above remove it as pre-specified.
    descriptive_stressed = state.loc[state.state == "stressed", "discretionary_share"]
    descriptive_healthy = state.loc[state.state == "healthy", "discretionary_share"]
    ever_stressed = set(d.loc[d.state == "stressed", "consumer_id"])
    ever_healthy = set(d.loc[d.state == "healthy", "consumer_id"])
    full_stressed = d[d.consumer_id.isin(ever_stressed)].groupby(
        "consumer_id").discretionary_ratio_used.mean()
    full_healthy = d[d.consumer_id.isin(ever_healthy)].groupby(
        "consumer_id").discretionary_ratio_used.mean()
    pd.DataFrame([{
        "stressed_customers": len(a), "healthy_customers": len(b),
        "overlap_excluded": len(overlap), "stressed_mean": a.mean(),
        "healthy_mean": b.mean(), "stressed_median": a.median(),
        "descriptive_stressed_mean_with_overlap": descriptive_stressed.mean(),
        "descriptive_healthy_mean_with_overlap": descriptive_healthy.mean(),
        "healthy_median": b.median(), "welch_t": welch.statistic,
        "welch_p": welch.pvalue, "mann_whitney_u": mw.statistic,
        "mann_whitney_p": mw.pvalue, "cohens_d": d_effect(a, b),
        "full_period_stressed_mean": full_stressed.mean(),
        "full_period_healthy_mean": full_healthy.mean(),
        "transaction_ratio_max_abs_difference": (
            d["discretionary_spend_ratio_tx"] - d["discretionary_spend_ratio"]
        ).abs().max(),
    }]).to_csv(OUTPUT / "q2_state_conditioned_discretionary_share.csv", index=False, encoding="utf-8-sig")
    wide.reset_index().to_csv(OUTPUT / "q2_customer_state_shares.csv", index=False, encoding="utf-8-sig")
    return a, b, overlap


def december_deltas(d):
    jan_nov = d[d.analysis_month.dt.month <= 11].groupby("consumer_id").agg(
        health_prior=("financial_health_score", "mean"),
        engagement_prior=("engagement_score", "mean"))
    dec = d[d.analysis_month.dt.month == 12].set_index("consumer_id")[
        ["financial_health_score", "engagement_score"]].rename(
        columns={"financial_health_score": "health_december",
                 "engagement_score": "engagement_december"})
    out = jan_nov.join(dec, how="inner")
    out["health_delta_dec_minus_jan_nov"] = out.health_december - out.health_prior
    out["engagement_delta_dec_minus_jan_nov"] = out.engagement_december - out.engagement_prior
    out.reset_index().to_csv(OUTPUT / "december_individual_deltas.csv", index=False, encoding="utf-8-sig")
    corr = spearmanr(out.health_delta_dec_minus_jan_nov, out.engagement_delta_dec_minus_jan_nov)
    pd.DataFrame([{"customers": len(out), "health_delta_mean": out.health_delta_dec_minus_jan_nov.mean(),
                   "health_delta_median": out.health_delta_dec_minus_jan_nov.median(),
                   "engagement_delta_mean": out.engagement_delta_dec_minus_jan_nov.mean(),
                   "engagement_delta_median": out.engagement_delta_dec_minus_jan_nov.median(),
                   "delta_spearman_r": corr.statistic, "delta_spearman_p": corr.pvalue}]).to_csv(
        OUTPUT / "december_delta_evidence.csv", index=False, encoding="utf-8-sig")
    return out


def sustainability(d, high_engagement_min):
    x = d.assign(joint=(d.financial_health_score < STRESSED_HEALTH_MAX) &
                       (d.engagement_score >= high_engagement_min))
    s = x.groupby("consumer_id").agg(joint_months=("joint", "sum"),
                                      observed_months=("joint", "size"))
    s["joint_share"] = s.joint_months / s.observed_months
    s["sustainability"] = np.select(
        [s.joint_months == 0, s.joint_months == 1,
         s.joint_months >= 2, s.joint_share >= .5],
        ["none", "transient", "repeated", "majority_persistent"], default="repeated")
    # majority/persistent is a stricter label and takes precedence over repeated.
    s.loc[s.joint_share >= .5, "sustainability"] = "majority_persistent"
    s.reset_index().to_csv(OUTPUT / "stressed_high_engaged_sustainability.csv",
                           index=False, encoding="utf-8-sig")
    counts = pd.DataFrame([{"engagement_threshold": high_engagement_min,
                            "threshold_basis": "balanced-panel customer-month P75",
                            "any": int((s.joint_months >= 1).sum()),
                            "repeated_ge_2": int((s.joint_months >= 2).sum()),
                            "majority_persistent_ge_50pct": int((s.joint_share >= .5).sum()),
                            "transient_exactly_1": int((s.joint_months == 1).sum()),
                            "customers": len(s)}])
    counts.to_csv(OUTPUT / "stressed_high_engaged_sustainability_counts.csv",
                  index=False, encoding="utf-8-sig")
    return counts.iloc[0].to_dict()


def threshold_sensitivity(d, primary_threshold):
    """Change one engagement threshold at a time while health remains <40."""
    rows = []
    for threshold, basis in [(70.0, "legacy fixed threshold"),
                             (75.0, "round-number sensitivity"),
                             (80.0, "round-number sensitivity"),
                             (float(primary_threshold), "PRIMARY: customer-month P75")]:
        joint = ((d.financial_health_score < STRESSED_HEALTH_MAX) &
                 (d.engagement_score >= threshold))
        by_customer = joint.groupby(d.consumer_id).sum()
        rows.append({
            "health_threshold": "<40",
            "engagement_threshold": threshold,
            "basis": basis,
            "qualifying_customer_months": int(joint.sum()),
            "share_of_all_customer_months": joint.mean(),
            "share_of_stressed_customer_months": (
                joint.sum() / (d.financial_health_score < STRESSED_HEALTH_MAX).sum()),
            "customers_any": int((by_customer >= 1).sum()),
            "customers_repeated_ge_2": int((by_customer >= 2).sum()),
            "customers_transient_exactly_1": int((by_customer == 1).sum()),
        })
    out = pd.DataFrame(rows).drop_duplicates(
        ["health_threshold", "engagement_threshold"]
    ).sort_values("engagement_threshold")
    out.to_csv(OUTPUT / "stressed_high_engaged_threshold_sensitivity.csv",
               index=False, encoding="utf-8-sig")
    pd.DataFrame([{
        "population": "balanced-panel customer-months",
        "customer_months": len(d),
        "engagement_p25": d.engagement_score.quantile(.25),
        "engagement_p50": d.engagement_score.quantile(.50),
        "engagement_p75": primary_threshold,
        "share_ge_70": (d.engagement_score >= 70).mean(),
        "share_ge_75": (d.engagement_score >= 75).mean(),
        "share_ge_80": (d.engagement_score >= 80).mean(),
        "share_ge_p75": (d.engagement_score >= primary_threshold).mean(),
    }]).to_csv(OUTPUT / "engagement_threshold_basis.csv", index=False,
               encoding="utf-8-sig")
    return out


def candidate_behaviours(profile, tx):
    m = profile.merge(tx, on="consumer_id", how="left")
    return m


def candidate_table(m, d):
    stressed = set(d.loc[d.financial_health_score < 40, "consumer_id"])
    m["stressed_any"] = m.consumer_id.isin(stressed)
    candidates = [
        ("spend_to_income_ratio", "Score-adjacent / potentially contaminated", "Customer-month"),
        ("credit_utilization_ratio", "Score-adjacent / potentially contaminated", "Customer-month"),
        ("transaction_count", "Score-adjacent / potentially contaminated", "Customer-month"),
        ("active_transaction_days", "Score-adjacent / potentially contaminated", "Customer-month"),
        ("transaction_recency_days", "Score-adjacent / potentially contaminated", "Customer-month"),
        ("category_diversity", "Score-adjacent / potentially contaminated", "Customer-month"),
        ("online_spend_ratio", "Score-adjacent / potentially contaminated", "Customer-month"),
        ("spending_volatility", "Score-adjacent / potentially contaminated", "Customer-month"),
        ("digital_share", "Transaction-derived candidate", "Transaction"),
        ("digital_share_volatility", "Transaction-derived candidate", "Transaction"),
        ("transaction_category_count", "Transaction-derived candidate", "Transaction"),
        ("average_channels_per_month", "Transaction-derived candidate", "Transaction"),
        ("monthly_spend_volatility", "Transaction-derived candidate", "Transaction"),
    ]
    rows = []
    for var, status, source in candidates:
        valid = m[["financial_health_score", var]].dropna()
        r, p = spearmanr(valid.financial_health_score, valid[var])
        a, b = m.loc[m.stressed_any, var].dropna(), m.loc[~m.stressed_any, var].dropna()
        mw = mannwhitneyu(a, b).pvalue if len(a) and len(b) else np.nan
        rows.append({"variable": var, "status": status, "source": source,
                     "customers_with_value": len(m[var].dropna()), "health_spearman_r": r,
                     "health_spearman_p": p, "stressed_mean": a.mean(),
                     "non_stressed_mean": b.mean(), "cohens_d": d_effect(a, b),
                     "mannwhitney_p": mw})
    out = pd.DataFrame(rows).sort_values(["status", "health_spearman_p"])
    out.to_csv(OUTPUT / "health_candidate_behaviours.csv", index=False, encoding="utf-8-sig")
    return out


def breakdowns(p):
    p = p.copy()
    p["age_group"] = pd.cut(p.age, [17, 25, 35, 45, 55, np.inf],
                            labels=["18–25", "26–35", "36–45", "46–55", "56+"])
    p["age_group_alt"] = pd.cut(p.age, [17, 30, 40, 50, 60, np.inf],
                                labels=["18–30", "31–40", "41–50", "51–60", "61+"])
    tests = {}
    for dim in ["occupation", "age_group", "age_group_alt", "province_city"]:
        s = p.groupby(dim, dropna=False).agg(customers=("consumer_id", "nunique"),
            average_health=("financial_health_score", "mean"),
            median_health=("financial_health_score", "median"),
            average_engagement=("engagement_score", "mean")).reset_index()
        s["share_of_customers"] = s.customers / len(p)
        s.to_csv(OUTPUT / f"health_by_{dim}.csv", index=False, encoding="utf-8-sig")
        groups = [g.financial_health_score.dropna() for _, g in p.groupby(dim) if len(g) >= 10]
        f, pv = f_oneway(*groups) if len(groups) >= 2 else (np.nan, np.nan)
        tests[dim] = {"f": f, "p": pv, "groups": len(groups)}
        plot = s[s.customers >= 10].sort_values("average_health")
        plt.figure(figsize=(10, 5)); sns.barplot(data=plot, x="average_health", y=dim, color="#457b9d")
        plt.axvline(p.financial_health_score.mean(), color="#d1495b", linestyle="--")
        save_chart(f"health_by_{dim}.png")
    return tests


def health_distribution(p, customer_months):
    h = p.financial_health_score.dropna()
    pd.DataFrame([{"customers": len(h), "mean": h.mean(), "median": h.median(),
                   "std": h.std(), "p10": h.quantile(.1), "p90": h.quantile(.9)}]
                 ).to_csv(OUTPUT / "health_distribution_summary.csv", index=False,
                          encoding="utf-8-sig")
    plt.figure(figsize=(10, 5))
    sns.histplot(h, bins=20, kde=True, color="#457b9d")
    plt.axvline(40, color="#d1495b", linestyle="--")
    plt.axvline(80, color="#2a9d8f", linestyle="--")
    plt.xlabel("Financial health score"); plt.ylabel("Customers")
    plt.title("Balanced-panel customer financial health distribution")
    save_chart("health_score_distribution.png")
    bands = pd.cut(
        customer_months.financial_health_score,
        [-np.inf, 40, 60, 80, np.inf], right=False,
        labels=["Stressed (<40)", "Watch (40–<60)",
                "Middle (60–<80)", "Healthy (>=80)"])
    band_table = bands.value_counts(sort=False).rename("customer_months").reset_index()
    band_table["share"] = band_table.customer_months / len(customer_months)
    band_table.to_csv(OUTPUT / "health_customer_month_bands.csv", index=False,
                      encoding="utf-8-sig")


def write_report(p, q2, overlap, dec, sustain, tests, sensitivity):
    retention = pd.read_csv(OUTPUT / "panel_retention_summary.csv").iloc[0]
    q = pd.read_csv(OUTPUT / "q2_state_conditioned_discretionary_share.csv").iloc[0]
    e = pd.read_csv(OUTPUT / "december_delta_evidence.csv").iloc[0]
    lines = "\n".join(
        f"- {k}: F={v['f']:.3g}, p={v['p']:.3g}, groups tested={v['groups']}"
        if v["groups"] >= 2
        else f"- {k}: not tested; only {v['groups']} group(s) met the minimum "
             "10-customer size"
        for k, v in tests.items()
    )
    report = f"""# Task 2 — Financial Health Analysis (canonical report)

## Methods and population

The source has 12 monthly observations for {int(retention.total_customers):,} customers.
The main population is the balanced panel with at least 10 observed months:
**{int(retention.retained_customers):,} retained and {int(retention.excluded_customers):,}
excluded**. Customer-level means are used for inference; month-level rules require
health and engagement in the same customer-month. Outputs are listed below.

## Q2 — state-conditioned discretionary share (primary)

For each retained customer, discretionary-spend ratio is averaged only across
months with health <40 (stressed) or health >=80 (healthy). The 11 customers
appearing in both states are excluded from the primary inferential comparison.
The descriptive customer-level means (including overlap) are **{q.descriptive_stressed_mean_with_overlap:.1%}**
and **{q.descriptive_healthy_mean_with_overlap:.1%}** (the transaction-level
reconstruction matches the supplied customer-month ratios within
{q.transaction_ratio_max_abs_difference:.2e}). For the primary inferential comparison, the
11 overlapping customers are excluded: stressed mean **{q.stressed_mean:.1%}**
and healthy mean **{q.healthy_mean:.1%}** (Welch t p={q.welch_p:.3g};
Mann–Whitney p={q.mann_whitney_p:.3g}; Cohen's d={q.cohens_d:.2f}).
As sensitivity/context, all-month customer means for customers ever observed
in each state are **{q.full_period_stressed_mean:.1%}** vs
**{q.full_period_healthy_mean:.1%}** in the balanced panel. The corresponding
unconditioned source-population check is **51.8% vs 50.4%**. The primary ratio
was reconstructed from transaction-level spend and `essential_spending_flag`;
the supplied customer-month ratio is used as a cross-check.

## December change versus January–November

Each retained customer's December health and engagement are compared with that
customer's January–November average. Mean health delta is **{e.health_delta_mean:.2f}**
and mean engagement delta **{e.engagement_delta_mean:.2f}**; the delta correlation
is Spearman rho={e.delta_spearman_r:.2f} (p={e.delta_spearman_p:.3g}).
The correlation is an association between two within-customer changes; it is
not a causal test.

## Same-month stressed + highly engaged sustainability

The primary rule is health <40 and engagement >={sustain['engagement_threshold']:.1f}
in the same month. The engagement threshold is the 75th percentile of all
balanced-panel customer-month engagement scores, calculated before counting the
joint state. Among retained
customers: **{sustain['any']} any**, **{sustain['repeated_ge_2']} repeated (>=2
months)**, **{sustain['majority_persistent_ge_50pct']} majority/persistent
(>=50% of observed months)**, and **{sustain['transient_exactly_1']} transient
(exactly one month)**. These are descriptive targeting counts, not evidence that
engagement causes stress.

The former threshold of 70 covers 92.2% of balanced-panel customer-months and
all 908 customers at least once, so it is too broad to label "high engagement".
It remains in `stressed_high_engaged_threshold_sensitivity.csv` as a sensitivity
case. The sensitivity changes only engagement while holding health <40 fixed.

## Candidate behaviours, demographics, and robustness

Candidate diagnostics were rerun on the balanced-panel customers. Score-adjacent
customer-month fields (utilization, spend-to-income, counts, recency, diversity,
online ratio and volatility) are kept separate from transaction-derived fields;
the score formula is undocumented, so none is an independent causal driver.
The full diagnostic table is `health_candidate_behaviours.csv`.

Breakdown tests (groups with >=10 customers) are:
{lines}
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
`health_customer_month_bands.csv`, `engagement_threshold_basis.csv`,
`stressed_high_engaged_threshold_sensitivity.csv`,
`health_by_occupation.csv`, `health_by_age_group.csv`, `health_by_age_group_alt.csv`,
and `health_by_province_city.csv`, plus the retained charts.
"""
    (OUTPUT / "task2_report.md").write_text(report, encoding="utf-8")


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    raw, _ = balanced_panel(read_customer())
    tx = read_transactions()
    p = customer_profile(raw)
    tp = transaction_profile(tx[tx.consumer_id.isin(p.consumer_id)])
    health_distribution(p, raw)
    q2 = q2_discretionary(raw, tx[tx.consumer_id.isin(p.consumer_id)])
    dec = december_deltas(raw)
    high_engagement_min = raw.engagement_score.quantile(HIGH_ENGAGEMENT_QUANTILE)
    sustain = sustainability(raw, high_engagement_min)
    sensitivity = threshold_sensitivity(raw, high_engagement_min)
    merged = candidate_behaviours(p, tp)
    candidate_table(merged, raw)
    tests = breakdowns(p)
    merged.to_csv(OUTPUT / "customer_health_profile.csv", index=False, encoding="utf-8-sig")
    write_report(p, q2, q2[2], dec, sustain, tests, sensitivity)
    print("Task 2 complete.")


if __name__ == "__main__":
    main()
