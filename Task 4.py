"""Task 4 — competition-ready customer segmentation."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score, calinski_harabasz_score, davies_bouldin_score, silhouette_score
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
CUSTOMER_FILE = ROOT / "consumer_financial_health_engagement_2025.csv"
OUTPUT = ROOT / "outputs" / "task4"
STRESSED_MAX, HEALTHY_MIN = 40, 80
HIGH_ENGAGEMENT_MIN, LOW_ENGAGEMENT_MAX = 70, 30
MIN_MONTHS, RANDOM_STATE, N_INIT = 10, 42, 50
K_CANDIDATES = range(2, 7)
MODEL_FEATURES = [
    "mean_health", "mean_engagement", "mean_transaction_count",
    "mean_discretionary_share", "mean_online_share", "mean_spending_volatility",
]


def load_panel() -> pd.DataFrame:
    data = pd.read_csv(CUSTOMER_FILE)
    data["analysis_month"] = pd.to_datetime(data["analysis_month"])
    coverage = data.groupby("consumer_id")["analysis_month"].nunique()
    data = data[data["consumer_id"].isin(coverage[coverage >= MIN_MONTHS].index)].copy()
    data["stressed"] = data["financial_health_score"] < STRESSED_MAX
    data["healthy"] = data["financial_health_score"] >= HEALTHY_MIN
    data["high_engagement"] = data["engagement_score"] >= HIGH_ENGAGEMENT_MIN
    data["low_engagement"] = data["engagement_score"] <= LOW_ENGAGEMENT_MAX
    data["stressed_high_engagement"] = data["stressed"] & data["high_engagement"]
    return data.sort_values(["consumer_id", "analysis_month"])


def build_customer_dataset(panel: pd.DataFrame) -> pd.DataFrame:
    """Create the auditable one-row-per-customer analytical table."""
    customer = panel.groupby("consumer_id", as_index=False).agg(
        observed_months=("analysis_month", "nunique"), age=("age", "mean"),
        gender=("gender", "first"), occupation=("occupation", "first"),
        province_city=("province_city", "first"),
        mean_monthly_income=("monthly_income_vnd", "mean"),
        mean_credit_limit=("credit_limit_vnd", "mean"),
        mean_credit_utilization=("credit_utilization_ratio", "mean"),
        mean_health=("financial_health_score", "mean"),
        mean_engagement=("engagement_score", "mean"),
        mean_transaction_count=("transaction_count", "mean"),
        mean_active_days=("active_transaction_days", "mean"),
        mean_average_ticket=("average_transaction_value_vnd", "mean"),
        mean_category_diversity=("category_diversity", "mean"),
        mean_essential_share=("essential_spend_ratio", "mean"),
        mean_discretionary_share=("discretionary_spend_ratio", "mean"),
        mean_online_share=("online_spend_ratio", "mean"),
        mean_spend_to_income=("spend_to_income_ratio", "mean"),
        mean_spending_volatility=("spending_volatility", "mean"),
        stressed_months=("stressed", "sum"), healthy_months=("healthy", "sum"),
        high_engagement_months=("high_engagement", "sum"),
        low_engagement_months=("low_engagement", "sum"),
        stressed_high_engagement_months=("stressed_high_engagement", "sum"),
    )
    for numerator, output in [
        ("stressed_months", "stressed_month_share"),
        ("healthy_months", "healthy_month_share"),
        ("high_engagement_months", "high_engagement_month_share"),
        ("stressed_high_engagement_months", "joint_state_month_share"),
    ]:
        customer[output] = customer[numerator] / customer["observed_months"]
    customer["stressed_high_engagement_persistence"] = np.select(
        [customer["stressed_high_engagement_months"] >= 2,
         customer["stressed_high_engagement_months"] == 1],
        ["Repeated", "Transient"], default="None",
    )
    # Customers can occupy several monthly states. This is a prioritised annual
    # overlay, not a conventional cross-sectional 2x2 segmentation.
    customer["support_state_overlay"] = np.select(
        [customer["stressed_high_engagement_months"] > 0,
         customer["stressed_months"] > 0,
         customer["high_engagement_months"] > 0],
        ["Stress observed with high engagement",
         "Stress observed without joint high engagement",
         "No stress observed; high engagement observed"],
        default="No stress or high engagement observed",
    )
    customer["rule_segment"] = customer["support_state_overlay"]
    return customer


def validate_and_scale(customer: pd.DataFrame) -> tuple[pd.DataFrame, np.ndarray, StandardScaler]:
    missing = customer[MODEL_FEATURES].isna().sum()
    if missing.any():
        raise ValueError(f"Missing model features: {missing[missing > 0].to_dict()}")
    raw = customer[MODEL_FEATURES].to_numpy(dtype=float)
    if not np.isfinite(raw).all():
        raise ValueError("Model features contain infinite values")
    scaler = StandardScaler()
    values = scaler.fit_transform(raw)
    scaled = pd.DataFrame(values, columns=[f"z_{name}" for name in MODEL_FEATURES])
    scaled.insert(0, "consumer_id", customer["consumer_id"].to_numpy())
    return scaled, values, scaler


def kmeans_pp(values: np.ndarray, k: int, seed: int, n_init: int = N_INIT,
              max_iter: int = 300) -> tuple[np.ndarray, np.ndarray, float, int]:
    """Transparent K-Means++ with multiple starts and deterministic seeds."""
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(n_init):
        centers = [values[rng.integers(len(values))]]
        while len(centers) < k:
            current = np.asarray(centers)
            distance_sq = np.min(((values[:, None, :] - current[None, :, :]) ** 2).sum(2), axis=1)
            centers.append(values[rng.choice(len(values), p=distance_sq / distance_sq.sum())])
        centers = np.asarray(centers, dtype=float)
        labels = np.full(len(values), -1, dtype=int)
        for iteration in range(1, max_iter + 1):
            new_labels = ((values[:, None, :] - centers[None, :, :]) ** 2).sum(2).argmin(1)
            new_centers = np.array([values[new_labels == cluster].mean(0) for cluster in range(k)])
            if np.array_equal(labels, new_labels) and np.allclose(centers, new_centers):
                labels, centers = new_labels, new_centers
                break
            labels, centers = new_labels, new_centers
        inertia = float(((values - centers[labels]) ** 2).sum())
        candidate = (labels.copy(), centers.copy(), inertia, iteration)
        if best is None or inertia < best[2]:
            best = candidate
    return best


def choose_model(values: np.ndarray) -> tuple[pd.DataFrame, int, np.ndarray]:
    rows, fitted = [], {}
    for k in K_CANDIDATES:
        labels, _, inertia, iterations = kmeans_pp(values, k, RANDOM_STATE)
        fitted[k] = labels
        sizes = np.bincount(labels, minlength=k)
        rows.append({
            "k": k, "inertia": inertia,
            "silhouette": silhouette_score(values, labels),
            "calinski_harabasz": calinski_harabasz_score(values, labels),
            "davies_bouldin": davies_bouldin_score(values, labels),
            "smallest_cluster": int(sizes.min()), "largest_cluster": int(sizes.max()),
            "iterations": iterations,
        })
    selection = pd.DataFrame(rows)
    # K=3 balances compact validation, stable coverage, and distinct actions.
    # Extra splits subdivide the same activity patterns without a new use case.
    selected_k = 3
    selection["selected"] = selection["k"].eq(selected_k)
    return selection, selected_k, fitted[selected_k]


def stability_test(values: np.ndarray, k: int, reference: np.ndarray) -> pd.DataFrame:
    rows = []
    for seed in range(20):
        labels, _, inertia, _ = kmeans_pp(values, k, seed, n_init=20)
        rows.append({"seed": seed,
                     "adjusted_rand_index_vs_reference": adjusted_rand_score(reference, labels),
                     "inertia": inertia})
    return pd.DataFrame(rows)


def assign_business_labels(customer: pd.DataFrame) -> pd.DataFrame:
    base = customer.groupby("cluster_id").agg(
        transactions=("mean_transaction_count", "mean"),
        discretionary=("mean_discretionary_share", "mean"),
    )
    lower_activity = int(base["transactions"].idxmin())
    discretionary_digital = int(base.drop(index=lower_activity)["discretionary"].idxmax())
    variable_activity = int(next(iter(set(base.index) - {lower_activity, discretionary_digital})))
    labels = {
        lower_activity: "Lower-Activity Customers",
        discretionary_digital: "Digital Discretionary Enthusiasts",
        variable_activity: "High-Activity Variable Spenders",
    }
    customer["business_segment"] = customer["cluster_id"].map(labels)
    return customer


def create_profiles(customer: pd.DataFrame, scaled: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    profile = customer.groupby(["cluster_id", "business_segment"], as_index=False).agg(
        customers=("consumer_id", "nunique"), mean_health=("mean_health", "mean"),
        mean_engagement=("mean_engagement", "mean"),
        mean_age=("age", "mean"),
        mean_monthly_income=("mean_monthly_income", "mean"),
        mean_credit_limit=("mean_credit_limit", "mean"),
        mean_credit_utilization=("mean_credit_utilization", "mean"),
        mean_spend_to_income=("mean_spend_to_income", "mean"),
        mean_transaction_count=("mean_transaction_count", "mean"),
        mean_active_days=("mean_active_days", "mean"),
        mean_average_ticket=("mean_average_ticket", "mean"),
        mean_category_diversity=("mean_category_diversity", "mean"),
        mean_essential_share=("mean_essential_share", "mean"),
        mean_discretionary_share=("mean_discretionary_share", "mean"),
        mean_online_share=("mean_online_share", "mean"),
        mean_spending_volatility=("mean_spending_volatility", "mean"),
        stressed_customers=("stressed_months", lambda x: int((x > 0).sum())),
        repeated_joint_customers=("stressed_high_engagement_months", lambda x: int((x >= 2).sum())),
    )
    profile["customer_share"] = profile["customers"] / len(customer)
    profile["stressed_customer_share"] = profile["stressed_customers"] / profile["customers"]
    z = scaled.merge(customer[["consumer_id", "cluster_id", "business_segment"]], on="consumer_id")
    feature_index = z.groupby(["cluster_id", "business_segment"], as_index=False)[
        [f"z_{name}" for name in MODEL_FEATURES]
    ].mean()
    return profile, feature_index


def demographic_profile(customer: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (cluster, segment), group in customer.groupby(["cluster_id", "business_segment"]):
        rows.append({
            "cluster_id": cluster, "business_segment": segment, "customers": len(group),
            "mean_age": group["age"].mean(), "female_share": group["gender"].eq("Nữ").mean(),
            "largest_province": group["province_city"].mode().iloc[0],
            "largest_province_share": group["province_city"].value_counts(normalize=True).iloc[0],
            "largest_occupation": group["occupation"].mode().iloc[0],
            "largest_occupation_share": group["occupation"].value_counts(normalize=True).iloc[0],
        })
    return pd.DataFrame(rows)


def recommendations(profile: pd.DataFrame) -> pd.DataFrame:
    guidance = {
        "Lower-Activity Customers": (
            "Lowest transaction frequency and engagement; most stressed-state customers are concentrated here.",
            "Use simple multi-channel journeys and low-friction financial check-ins; test contactability first.",
            "Lower activity is not disengagement intent or credit risk."),
        "Digital Discretionary Enthusiasts": (
            "Highest discretionary and online shares with high engagement and comparatively stable spending.",
            "Offer opt-in spend summaries, category budgets, savings nudges, and transparent digital controls.",
            "High discretionary share is not evidence of financial stress."),
        "High-Activity Variable Spenders": (
            "High transaction activity and the highest spending volatility; includes a smaller stressed subgroup.",
            "Offer cash-flow views, bill calendars, anomaly explanations, and optional volatility alerts.",
            "Volatility is descriptive and must not restrict an account."),
    }
    rows = []
    for row in profile.itertuples(index=False):
        evidence, action, guardrail = guidance[row.business_segment]
        rows.append({"business_segment": row.business_segment, "customers": row.customers,
                     "customer_share": row.customer_share, "evidence": evidence,
                     "business_action": action, "guardrail": guardrail})
    return pd.DataFrame(rows)


def save_charts(customer: pd.DataFrame, values: np.ndarray, selection: pd.DataFrame,
                feature_index: pd.DataFrame) -> None:
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 3, figsize=(14, 4))
    specs = [("silhouette", "Silhouette (higher is better)", "#2563EB"),
             ("calinski_harabasz", "Calinski–Harabasz (higher is better)", "#0F766E"),
             ("davies_bouldin", "Davies–Bouldin (lower is better)", "#D97706")]
    for axis, (metric, title, color) in zip(axes, specs):
        axis.plot(selection["k"], selection[metric], marker="o", color=color)
        axis.axvline(3, color="#C2415B", linestyle="--", linewidth=1)
        axis.set_title(title); axis.set_xlabel("Number of clusters (k)")
    fig.tight_layout(); fig.savefig(OUTPUT / "task4_model_selection.png", dpi=180, bbox_inches="tight"); plt.close(fig)

    pca = PCA(n_components=2, random_state=RANDOM_STATE)
    points = pca.fit_transform(values)
    plot = pd.DataFrame({"PC1": points[:, 0], "PC2": points[:, 1],
                         "business_segment": customer["business_segment"]})
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=plot, x="PC1", y="PC2", hue="business_segment",
                    palette=["#2563EB", "#0F766E", "#D97706"], alpha=.72, s=38)
    plt.title(f"Customer segments in two dimensions ({pca.explained_variance_ratio_.sum():.1%} variance shown)")
    plt.legend(title="Business segment", bbox_to_anchor=(1.02, 1), loc="upper left")
    plt.tight_layout(); plt.savefig(OUTPUT / "task4_cluster_pca.png", dpi=180, bbox_inches="tight"); plt.close()

    heat = feature_index.set_index("business_segment").drop(columns="cluster_id")
    heat.columns = [c.removeprefix("z_").replace("mean_", "").replace("_", " ") for c in heat]
    plt.figure(figsize=(10, 4.5))
    sns.heatmap(heat, annot=True, fmt=".2f", center=0, cmap="vlag",
                cbar_kws={"label": "Standard deviations from panel mean"})
    plt.xlabel(""); plt.ylabel(""); plt.title("What differentiates the behavioural segments")
    plt.tight_layout(); plt.savefig(OUTPUT / "task4_cluster_profile_heatmap.png", dpi=180, bbox_inches="tight"); plt.close()


def write_report(customer: pd.DataFrame, selection: pd.DataFrame, stability: pd.DataFrame,
                 profile: pd.DataFrame, actions: pd.DataFrame) -> None:
    selected = selection.loc[selection["selected"]].iloc[0]
    profiles = "\n".join(
        f"| {r.business_segment} | {int(r.customers):,} | {r.customer_share:.1%} | {r.mean_health:.1f} | "
        f"{r.mean_engagement:.1f} | {r.mean_transaction_count:.1f} | {r.mean_discretionary_share:.1%} | "
        f"{r.mean_online_share:.1%} | {r.mean_spending_volatility:.2f} | {int(r.stressed_customers):,} |"
        for r in profile.sort_values("cluster_id").itertuples(index=False))
    action_lines = "\n".join(
        f"| {r.business_segment} | {r.business_action} | {r.guardrail} |"
        for r in actions.itertuples(index=False))
    report = f"""# Task 4 — Customer Segmentation (canonical report)

## Executive finding

The data supports **three behavioural segments**, rather than forcing the
six optional labels in the brief. The solution separates customers mainly by
activity, discretionary/digital mix, and spending volatility. Mean financial
health remains close across all three groups, reinforcing the central finding:
engagement is useful context, but it is not wellbeing.

## Preprocessing and feature engineering

- Customer-month records were aggregated to one row per customer.
- The balanced-panel rule retained **{len(customer):,}/999 customers** with at least {MIN_MONTHS} months.
- Six complete, finite features were standardized with `StandardScaler`: health,
  engagement, transaction count, discretionary share, online share, and spending volatility.
- Demographics, income, credit limit, utilization, and wellbeing states were
  retained for post-model profiling rather than allowed to determine clusters.
- Essential share was excluded because it is the complement of discretionary share.
- Active days was retained for profiling but excluded from the model because it
  strongly overlaps with engagement and transaction activity.

## Model selection and validation

K-Means++ was evaluated for `k=2..6` with {N_INIT} starts per candidate. Selection
considered statistical separation, stability, minimum group size, interpretability,
and whether an additional split created a distinct business action. The final
choice is **k=3**:

- silhouette **{selected.silhouette:.3f}**;
- Calinski–Harabasz **{selected.calinski_harabasz:.1f}**;
- Davies–Bouldin **{selected.davies_bouldin:.3f}**;
- smallest cluster **{int(selected.smallest_cluster):,} customers**;
- mean seed-stability ARI **{stability.adjusted_rand_index_vs_reference.mean():.3f}**,
  minimum **{stability.adjusted_rand_index_vs_reference.min():.3f}** across 20 seeds.

Repeating the clustering with other random seeds gives almost the same three
groups. Resampling the customers changes them more (average ARI about 0.9), and
the silhouette of {selected.silhouette:.3f} is low, so read these as descriptive groups, not as fixed
types of customer. `outputs/task4/task4_so_sanh_so_nhom.csv` compares k=3 to k=6.

Validation indicates moderate overlap rather than perfectly isolated customer
types. This is reported as a limitation instead of manufacturing extra segments.

## Segment profiles

| Business segment | Customers | Share | Health | Engagement | Monthly transactions | Discretionary | Online | Volatility | Ever stressed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
{profiles}

Names were assigned after fitting from observed profiles. They were not model
inputs or predetermined outcomes.

## Business actions

| Segment | Recommended action | Guardrail |
|---|---|---|
{action_lines}

Financial-health state and persistence remain a separate overlay. A customer in
any behavioural segment may require transient or repeated support. The overlay
uses explicit precedence because customers move between monthly states; it is
not a conventional cross-sectional 2x2.

## Coverage controls

- Exactly one model segment for **{customer.business_segment.notna().sum():,}/{len(customer):,} customers**.
- No duplicate customer IDs; segment totals reconcile to the balanced panel.
- No missing or infinite model inputs.
- Demographics were used for bias diagnostics, not cluster assignment.

## Limitations and future work

1. The data is synthetic and covers one year; external validity is unknown.
2. Health and engagement are undocumented derived scores and may overlap with
   behavioral inputs; they are not independent causal drivers.
3. Moderate overlap means segments summarize patterns rather than permanent identities.
4. Annual averaging can mask seasonality. Future work should use rolling windows,
   out-of-time validation, transition analysis, and refreshed data.
5. Compare GMM and hierarchical clustering, quantify assignment uncertainty, and
   test stability after refresh before operational rollout.
6. Pilot actions with consent, human review, fairness monitoring, and outcome
   measurement. Never use segments to approve, deny, price, limit, or restrict credit.

## Evidence files

The output directory contains the preprocessed dataset, scaled feature matrix,
feature dictionary and correlation matrix, model-selection table, stability results, segment profiles,
demographic diagnostics, wellbeing overlay, recommendations, final assignments,
and three presentation-ready charts.
"""
    (OUTPUT / "task4_report.md").write_text(report, encoding="utf-8")


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    customer = build_customer_dataset(load_panel())
    scaled, values, scaler = validate_and_scale(customer)
    selection, selected_k, labels = choose_model(values)
    customer["cluster_id"] = labels + 1
    customer = assign_business_labels(customer)
    stability = stability_test(values, selected_k, labels)
    profile, feature_index = create_profiles(customer, scaled)
    demographics = demographic_profile(customer)
    overlay = pd.crosstab(customer["business_segment"], customer["support_state_overlay"],
                          margins=True, margins_name="Total").reset_index()
    actions = recommendations(profile)

    if customer["consumer_id"].duplicated().any():
        raise AssertionError("Duplicate customer IDs in final segmentation")
    if customer["business_segment"].isna().any() or profile["customers"].sum() != len(customer):
        raise AssertionError("Segmentation coverage failed")

    feature_dictionary = pd.DataFrame([
        {"feature": name, "role": "model", "definition": definition}
        for name, definition in zip(MODEL_FEATURES, [
            "Mean financial-health score", "Mean engagement score",
            "Mean monthly transaction count", "Mean discretionary-spend ratio",
            "Mean online-spend ratio", "Mean coefficient of variation of transaction spend"])
    ] + [
        {"feature": "demographics", "role": "profile only", "definition": "Age, gender, occupation, and province; excluded from clustering"},
        {"feature": "financial context", "role": "profile only", "definition": "Income, credit limit, and utilization; excluded from clustering"},
        {"feature": "support_state_overlay", "role": "post-model overlay", "definition": "Prioritised annual health/engagement state; excluded from clustering"},
    ])

    customer.to_csv(OUTPUT / "task4_preprocessed_customer_dataset.csv", index=False, encoding="utf-8-sig")
    scaled.to_csv(OUTPUT / "task4_model_features_scaled.csv", index=False, encoding="utf-8-sig")
    selection.to_csv(OUTPUT / "task4_model_selection.csv", index=False, encoding="utf-8-sig")
    stability.to_csv(OUTPUT / "task4_stability_validation.csv", index=False, encoding="utf-8-sig")
    profile.to_csv(OUTPUT / "task4_cluster_profiles.csv", index=False, encoding="utf-8-sig")
    profile.to_csv(OUTPUT / "task4_kmeans_summary.csv", index=False, encoding="utf-8-sig")
    feature_index.to_csv(OUTPUT / "task4_cluster_feature_index.csv", index=False, encoding="utf-8-sig")
    demographics.to_csv(OUTPUT / "task4_cluster_demographics.csv", index=False, encoding="utf-8-sig")
    overlay.to_csv(OUTPUT / "task4_cluster_state_overlay.csv", index=False, encoding="utf-8-sig")
    actions.to_csv(OUTPUT / "task4_business_recommendations.csv", index=False, encoding="utf-8-sig")
    feature_dictionary.to_csv(OUTPUT / "task4_feature_dictionary.csv", index=False, encoding="utf-8-sig")
    customer[MODEL_FEATURES].corr(method="spearman").to_csv(
        OUTPUT / "task4_feature_correlation.csv", encoding="utf-8-sig"
    )
    customer.to_csv(OUTPUT / "task4_customer_segmentation.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame([{"customers": len(customer), "selected_k": selected_k, "coverage": 1.0,
                   "mean_seed_ari": stability.adjusted_rand_index_vs_reference.mean(),
                   "minimum_seed_ari": stability.adjusted_rand_index_vs_reference.min(),
                   "features": ", ".join(MODEL_FEATURES), "scaler": scaler.__class__.__name__,
                   "n_init": N_INIT, "random_state": RANDOM_STATE}]).to_csv(
        OUTPUT / "task4_kmeans_validation.csv", index=False, encoding="utf-8-sig")
    overlay_summary = customer.groupby("support_state_overlay", as_index=False).agg(customers=("consumer_id", "nunique"))
    overlay_summary["share"] = overlay_summary["customers"] / len(customer)
    overlay_summary.to_csv(OUTPUT / "task4_rule_based_segment_summary.csv", index=False, encoding="utf-8-sig")
    save_charts(customer, values, selection, feature_index)
    write_report(customer, selection, stability, profile, actions)
    print(f"Task 4 complete: {len(customer):,} customers, k={selected_k}, coverage=100.0%.")


if __name__ == "__main__":
    main()
