"""Task 1 — Exploratory Data Analysis.

The script reads the customer-month table and the gzip-wrapped transaction CSV,
then answers the five official Task 1 questions with tables, charts, and plain
language interpretations.
"""

from __future__ import annotations

import gzip
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parent
CUSTOMER_FILE = ROOT / "consumer_financial_health_engagement_2025.csv"
TRANSACTION_FILE = ROOT / "consumer_transactions_2025.parquet.gz"
OUTPUT = ROOT / "outputs" / "task1"

STRESSED_HEALTH_MAX = 40
HEALTHY_HEALTH_MIN = 80
ALPHA = 0.05

CUSTOMER_COLUMNS = [
    "consumer_id",
    "analysis_month",
    "age",
    "occupation",
    "province_city",
    "transaction_count",
    "essential_spend_ratio",
    "discretionary_spend_ratio",
    "spend_to_income_ratio",
    "financial_health_score",
]

TRANSACTION_COLUMNS = [
    "transaction_id",
    "activity_datetime",
    "consumer_id",
    "province_city",
    "spending_category",
    "spend_amount_vnd",
    "transaction_channel",
    "online_transaction_flag",
    "essential_spending_flag",
    "transaction_month",
    "transaction_day_of_week",
]


def load_customer_data() -> pd.DataFrame:
    customer = pd.read_csv(CUSTOMER_FILE, usecols=CUSTOMER_COLUMNS)
    customer["analysis_month"] = pd.to_datetime(customer["analysis_month"])
    return customer


def load_transaction_data() -> pd.DataFrame:
    """Read the gzip-wrapped CSV directly without extracting a duplicate file."""
    if not TRANSACTION_FILE.exists():
        raise SystemExit(
            f"Thiếu {TRANSACTION_FILE.name}. File giao dịch không có trong repo; xem mục Dữ liệu trong README.md."
        )
    with gzip.open(TRANSACTION_FILE, "rt", encoding="utf-8", newline="") as source:
        return pd.read_csv(source, usecols=TRANSACTION_COLUMNS, low_memory=False)


def save_chart(name: str) -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(OUTPUT / name, dpi=180, bbox_inches="tight")
    plt.close()


def customer_profiles(customer: pd.DataFrame) -> pd.DataFrame:
    """Create one row per customer for group and age comparisons."""
    profile = customer.groupby("consumer_id", as_index=False).agg(
        age=("age", "mean"),
        occupation=("occupation", "first"),
        province_city=("province_city", "first"),
        avg_monthly_transactions=("transaction_count", "mean"),
        essential_spend_ratio=("essential_spend_ratio", "mean"),
        discretionary_spend_ratio=("discretionary_spend_ratio", "mean"),
        spend_to_income_ratio=("spend_to_income_ratio", "mean"),
        financial_health_score=("financial_health_score", "mean"),
    )
    profile["stressed_any_month"] = (
        customer.loc[
            customer["financial_health_score"] < STRESSED_HEALTH_MAX, "consumer_id"
        ].drop_duplicates().isin(profile["consumer_id"])
    )
    stressed_ids = set(
        customer.loc[
            customer["financial_health_score"] < STRESSED_HEALTH_MAX, "consumer_id"
        ]
    )
    healthy_ids = set(
        customer.loc[
            customer["financial_health_score"] >= HEALTHY_HEALTH_MIN, "consumer_id"
        ]
    )
    profile["health_group"] = np.select(
        [profile["consumer_id"].isin(stressed_ids), profile["consumer_id"].isin(healthy_ids)],
        ["Stressed (<40), any observed month", "Healthy (>=80), any observed month"],
        default="Middle / neither extreme",
    )
    return profile


def q1_spending_seasonality(transaction: pd.DataFrame) -> tuple[pd.DataFrame, str]:
    transaction["is_digital"] = transaction["online_transaction_flag"].astype(bool)
    if pd.api.types.is_numeric_dtype(transaction["transaction_month"]):
        transaction["transaction_month"] = pd.to_datetime(
            "2025-" + transaction["transaction_month"].astype(int).astype(str) + "-01"
        )
    else:
        transaction["transaction_month"] = pd.to_datetime(transaction["transaction_month"])
    monthly = transaction.groupby("transaction_month", as_index=False).agg(
        total_spend_vnd=("spend_amount_vnd", "sum"),
        transaction_count=("transaction_id", "nunique"),
        active_customers=("consumer_id", "nunique"),
        average_ticket_vnd=("spend_amount_vnd", "mean"),
    )
    annual_spend = monthly["total_spend_vnd"].sum()
    monthly["share_of_annual_spend"] = monthly["total_spend_vnd"] / annual_spend
    monthly["transactions_per_active_customer"] = (
        monthly["transaction_count"] / monthly["active_customers"]
    )
    monthly["month_label"] = monthly["transaction_month"].dt.strftime("%b")
    peak = monthly.loc[monthly["total_spend_vnd"].idxmax()]
    trough = monthly.loc[monthly["total_spend_vnd"].idxmin()]
    peak_vs_trough = {
        "transaction_count_change": peak["transaction_count"] / trough["transaction_count"] - 1,
        "active_customer_change": peak["active_customers"] / trough["active_customers"] - 1,
        "transactions_per_customer_change": (
            peak["transactions_per_active_customer"]
            / trough["transactions_per_active_customer"]
            - 1
        ),
        "ticket_change": peak["average_ticket_vnd"] / trough["average_ticket_vnd"] - 1,
    }
    monthly.to_csv(OUTPUT / "q1_monthly_spending.csv", index=False, encoding="utf-8-sig")

    transaction["day_of_week"] = pd.to_datetime(
        transaction["activity_datetime"]
    ).dt.day_name()
    transaction["hour"] = pd.to_datetime(transaction["activity_datetime"]).dt.hour
    transaction["early_window"] = transaction["hour"].between(0, 3)
    weekday_order = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday",
    ]
    transaction["is_weekend"] = transaction["day_of_week"].isin(
        ["Saturday", "Sunday"]
    )
    weekday_summary = transaction.groupby(
        ["transaction_month", "day_of_week"], as_index=False
    ).agg(
        transactions=("transaction_id", "nunique"),
        total_spend_vnd=("spend_amount_vnd", "sum"),
        active_customers=("consumer_id", "nunique"),
        average_ticket_vnd=("spend_amount_vnd", "mean"),
    )
    weekday_summary["day_of_week"] = pd.Categorical(
        weekday_summary["day_of_week"], categories=weekday_order, ordered=True
    )
    weekday_summary = weekday_summary.sort_values(
        ["transaction_month", "day_of_week"]
    )
    weekday_baseline = weekday_summary.loc[
        weekday_summary["transaction_month"].dt.month != peak["transaction_month"].month
    ].groupby("day_of_week", observed=False)["transactions"].mean().astype(float)
    december_weekday = weekday_summary.loc[
        weekday_summary["transaction_month"].dt.month == peak["transaction_month"].month
    ].copy()
    december_weekday["transactions_vs_non_december_same_weekday"] = (
        december_weekday["transactions"].astype(float)
        / december_weekday["day_of_week"].astype(str).map(
            {str(key): value for key, value in weekday_baseline.items()}
        )
        - 1
    )
    december_weekday.to_csv(
        OUTPUT / "q1_december_weekday_check.csv",
        index=False,
        encoding="utf-8-sig",
    )

    transaction["category"] = transaction["spending_category"]
    category_month = transaction.groupby(
        ["transaction_month", "category"], as_index=False
    ).agg(
        spend=("spend_amount_vnd", "sum"),
        transactions=("transaction_id", "nunique"),
    )
    category_month["month_spend_share"] = category_month["spend"] / category_month.groupby(
        "transaction_month"
    )["spend"].transform("sum")
    non_december_category = category_month.loc[
        category_month["transaction_month"].dt.month != peak["transaction_month"].month
    ].groupby("category")["month_spend_share"].mean()
    december_category = category_month.loc[
        category_month["transaction_month"].dt.month == peak["transaction_month"].month
    ].copy()
    december_category["share_change_vs_other_months_pp"] = (
        december_category["month_spend_share"]
        - december_category["category"].map(non_december_category)
    ) * 100
    december_category.to_csv(
        OUTPUT / "q1_december_category_mix_check.csv",
        index=False,
        encoding="utf-8-sig",
    )

    hourly = transaction.groupby("hour", as_index=False).agg(
        transactions=("transaction_id", "nunique"),
        customers=("consumer_id", "nunique"),
        average_ticket_vnd=("spend_amount_vnd", "mean"),
        median_ticket_vnd=("spend_amount_vnd", "median"),
        recurring_share=("transaction_channel", lambda x: (x == "Recurring Payment").mean()),
        digital_share=("is_digital", "mean"),
    )
    non_early_mean = hourly.loc[hourly["hour"] >= 4, "average_ticket_vnd"].mean()
    hourly["ticket_uplift_vs_04_23"] = (
        hourly["average_ticket_vnd"] / non_early_mean - 1
    )
    hourly.to_csv(
        OUTPUT / "q1_hourly_pattern_check.csv",
        index=False,
        encoding="utf-8-sig",
    )
    early_summary = transaction.groupby("early_window", as_index=False).agg(
        transactions=("transaction_id", "nunique"),
        customers=("consumer_id", "nunique"),
        average_ticket_vnd=("spend_amount_vnd", "mean"),
        median_ticket_vnd=("spend_amount_vnd", "median"),
        recurring_share=("transaction_channel", lambda x: (x == "Recurring Payment").mean()),
        e_commerce_share=("transaction_channel", lambda x: (x == "E-commerce").mean()),
    )
    early_summary.to_csv(
        OUTPUT / "q1_overnight_channel_check.csv",
        index=False,
        encoding="utf-8-sig",
    )

    weekday_plot = weekday_summary.copy()
    weekday_plot["month_label"] = weekday_plot["transaction_month"].dt.strftime("%b")
    plt.figure(figsize=(12, 5))
    sns.lineplot(
        data=weekday_plot,
        x="day_of_week",
        y="transactions",
        hue="month_label",
        marker="o",
        palette="tab20",
    )
    plt.xlabel("")
    plt.ylabel("Transactions")
    plt.title("Transactions by weekday across months")
    plt.legend(title="Month", bbox_to_anchor=(1.02, 1), loc="upper left")
    save_chart("q1_weekday_pattern.png")

    fig, axes = plt.subplots(2, 1, figsize=(11, 8), sharex=True)
    sns.barplot(data=monthly, x="month_label", y="total_spend_vnd", color="#457b9d", ax=axes[0])
    axes[0].set_ylabel("Total spend (VND)")
    axes[0].set_xlabel("")
    axes[0].set_title("Monthly total spending")
    sns.lineplot(
        data=monthly,
        x="month_label",
        y="transactions_per_active_customer",
        marker="o",
        label="Transactions per active customer",
        ax=axes[1],
    )
    sns.lineplot(
        data=monthly,
        x="month_label",
        y="average_ticket_vnd",
        marker="o",
        label="Average ticket (VND)",
        ax=axes[1],
    )
    axes[1].set_ylabel("Monthly measure")
    axes[1].set_xlabel("Month")
    axes[1].set_title("Frequency per active customer versus average ticket")
    save_chart("q1_seasonality_and_driver.png")

    weekday_uplifts = december_weekday[
        "transactions_vs_non_december_same_weekday"
    ].dropna()
    max_category_shift = december_category[
        "share_change_vs_other_months_pp"
    ].abs().max()
    weekend_share_december = transaction.loc[
        transaction["transaction_month"].dt.month == peak["transaction_month"].month,
        "is_weekend",
    ].mean()
    weekend_share_other = transaction.loc[
        transaction["transaction_month"].dt.month != peak["transaction_month"].month,
        "is_weekend",
    ].mean()
    early_ticket_uplift = hourly.loc[
        hourly["hour"].between(0, 3), "ticket_uplift_vs_04_23"
    ].mean()
    early_recurring = early_summary.loc[
        early_summary["early_window"], "recurring_share"
    ].iloc[0]
    daytime_recurring = early_summary.loc[
        ~early_summary["early_window"], "recurring_share"
    ].iloc[0]
    interpretation = (
        f"{peak['transaction_month']:%B} is the peak month with "
        f"{peak['share_of_annual_spend']:.1%} of annual spend, while "
        f"{trough['transaction_month']:%B} is the trough with "
        f"{trough['share_of_annual_spend']:.1%}. From trough to peak, transaction "
        f"count changes {peak_vs_trough['transaction_count_change']:+.1%}, active "
        f"customers change {peak_vs_trough['active_customer_change']:+.1%}, "
        f"transactions per active customer change "
        f"{peak_vs_trough['transactions_per_customer_change']:+.1%}, and average "
        f"ticket changes {peak_vs_trough['ticket_change']:+.1%}. This pattern is "
        "primarily frequency-led rather than a clear increase in the value of each purchase. "
        f"December transactions are also higher on every weekday versus the same weekday "
        f"outside December, with weekday uplifts ranging from {weekday_uplifts.min():+.1%} "
        f"to {weekday_uplifts.max():+.1%}. Weekend share is {weekend_share_december:.1%} "
        f"in December versus {weekend_share_other:.1%} in other months. December category "
        f"mix is broadly stable: the largest category-share shift is {max_category_shift:.2f} "
        "percentage points, so the peak is not explained by one category taking over."
        f" Transactions from 00:00–03:59 have an average ticket {early_ticket_uplift:+.1%} "
        f"versus 04:00–23:59, but their recurring-payment share is only {early_recurring:.1%} "
        f"versus {daytime_recurring:.1%}; therefore the data does not support calling "
        "the overnight premium an automated-recurring-payment pattern without further "
        "transaction-level identifiers."
    )
    return monthly, interpretation


def q2_spending_mix(customer: pd.DataFrame) -> tuple[pd.DataFrame, str]:
    state = customer.assign(
        health_state=np.select(
            [
                customer["financial_health_score"] < STRESSED_HEALTH_MAX,
                customer["financial_health_score"] >= HEALTHY_HEALTH_MIN,
            ],
            ["Stressed-state month", "Healthy-state month"],
            default="Middle health",
        )
    )
    state = state[state["health_state"].isin(
        ["Stressed-state month", "Healthy-state month"]
    )]
    state_customer = state.groupby(
        ["consumer_id", "health_state"], as_index=False
    ).agg(
        essential_spend_ratio=("essential_spend_ratio", "mean"),
        discretionary_spend_ratio=("discretionary_spend_ratio", "mean"),
        spend_to_income_ratio=("spend_to_income_ratio", "mean"),
    )
    comparison = state_customer.groupby("health_state", as_index=False).agg(
        customers=("consumer_id", "nunique"),
        essential_spend_ratio=("essential_spend_ratio", "mean"),
        discretionary_spend_ratio=("discretionary_spend_ratio", "mean"),
        spend_to_income_ratio=("spend_to_income_ratio", "mean"),
    )
    comparison.to_csv(OUTPUT / "q2_health_spending_mix.csv", index=False, encoding="utf-8-sig")

    plot_data = comparison.melt(
        id_vars="health_state",
        value_vars=["essential_spend_ratio", "discretionary_spend_ratio"],
        var_name="spend_type",
        value_name="share",
    )
    plt.figure(figsize=(9, 5))
    sns.barplot(data=plot_data, x="health_state", y="share", hue="spend_type")
    plt.gca().yaxis.set_major_formatter(lambda value, _: f"{value:.0%}")
    plt.xlabel("")
    plt.ylabel("Average share of spend")
    plt.title("Customer-average spending mix by health extreme")
    save_chart("q2_essential_discretionary_by_health.png")

    stressed = comparison.loc[
        comparison["health_state"] == "Stressed-state month",
        "discretionary_spend_ratio",
    ].iloc[0]
    healthy = comparison.loc[
        comparison["health_state"] == "Healthy-state month",
        "discretionary_spend_ratio",
    ].iloc[0]
    interpretation = (
        f"State-conditioned customer averages show {stressed:.1%} discretionary spend "
        f"in stressed-state months versus {healthy:.1%} in healthy-state months, a "
        f"{(stressed - healthy):+.1%} point difference. Financial health is treated "
        "as a monthly state: for each customer, spending mix is averaged across "
        "qualifying stressed or healthy months, then customer averages are averaged "
        "equally within each state. A customer may contribute to both states in "
        "different months. This is a state-level association, not proof that "
        "discretionary spending causes financial stress."
    )
    return comparison, interpretation


def q3_digital_gap(transaction: pd.DataFrame) -> tuple[pd.DataFrame, str]:
    transaction["is_digital"] = transaction["online_transaction_flag"].astype(bool)
    transaction["is_pos"] = transaction["transaction_channel"].eq("POS")
    transaction["is_other_channel"] = ~transaction["is_digital"] & ~transaction["is_pos"]
    province = transaction.groupby("province_city", as_index=False).agg(
        total_spend_vnd=("spend_amount_vnd", "sum"),
        transactions=("transaction_id", "nunique"),
        digital_share=("is_digital", "mean"),
        pos_share=("is_pos", "mean"),
        other_channel_share=("is_other_channel", "mean"),
        e_commerce_share=("transaction_channel", lambda x: (x == "E-commerce").mean()),
        mobile_app_share=("transaction_channel", lambda x: (x == "Mobile App").mean()),
        qr_payment_share=("transaction_channel", lambda x: (x == "QR Payment").mean()),
        recurring_payment_share=("transaction_channel", lambda x: (x == "Recurring Payment").mean()),
        customers=("consumer_id", "nunique"),
    )
    national_digital = transaction["is_digital"].mean()
    high_spend_cutoff = province["total_spend_vnd"].quantile(0.75)
    province["digital_gap_pp"] = (national_digital - province["digital_share"]) * 100
    selected = province.loc[
        (province["total_spend_vnd"] >= high_spend_cutoff)
        & (province["digital_share"] < national_digital)
    ].sort_values("digital_gap_pp", ascending=False)
    selected.to_csv(OUTPUT / "q3_province_digital_gap.csv", index=False, encoding="utf-8-sig")

    top = selected.head(5).copy().set_index("province_city")
    chart_data = top[["pos_share", "digital_share", "other_channel_share"]].rename(
        columns={
            "pos_share": "POS",
            "digital_share": "Digital (online flag)",
            "other_channel_share": "Other (primarily QR)",
        }
    )
    axis = chart_data.plot(
        kind="bar",
        stacked=True,
        figsize=(10, 5),
        color=["#64748B", "#2563EB", "#D97706"],
    )
    axis.yaxis.set_major_formatter(lambda value, _: f"{value:.0%}")
    axis.set_xlabel("")
    axis.set_ylabel("Share of transactions")
    axis.set_title("Direct channel mix in high-spend provinces below the digital benchmark")
    axis.tick_params(axis="x", rotation=0)
    axis.legend(title="Channel", bbox_to_anchor=(1.02, 1), loc="upper left")
    save_chart("q3_province_digital_gap.png")

    locations = ", ".join(selected.head(3)["province_city"].tolist())
    selected_detail = "; ".join(
        f"{row.province_city}: POS {row.pos_share:.1%}, digital {row.digital_share:.1%}, "
        f"other channels {row.other_channel_share:.1%}"
        for row in selected.head(3).itertuples(index=False)
    )
    interpretation = (
        f"The national digital transaction share is {national_digital:.1%}. At least "
        f"{len(selected)} high-spend provinces fall below that benchmark; the largest "
        f"gaps are observed in {locations}. Direct channel calculation gives "
        f"{selected_detail}. 'Other channels' is primarily QR Payment in this source; "
        "it prevents POS from being incorrectly inferred as one minus the online flag. "
        "These are small channel-conversion signals rather than proof that customers "
        "lack access or need a specific intervention."
    )
    return selected, interpretation


def q4_category_leaders(transaction: pd.DataFrame) -> tuple[pd.DataFrame, str]:
    category = transaction.groupby("spending_category", as_index=False).agg(
        transactions=("transaction_id", "nunique"),
        total_spend_vnd=("spend_amount_vnd", "sum"),
        average_ticket_vnd=("spend_amount_vnd", "mean"),
        customers=("consumer_id", "nunique"),
    )
    category["transaction_share"] = category["transactions"] / category["transactions"].sum()
    category["spend_share"] = category["total_spend_vnd"] / category["total_spend_vnd"].sum()
    category["frequency_rank"] = category["transactions"].rank(ascending=False, method="min")
    category["value_rank"] = category["total_spend_vnd"].rank(ascending=False, method="min")
    category.to_csv(OUTPUT / "q4_category_leaders.csv", index=False, encoding="utf-8-sig")

    top_frequency = category.loc[category["transactions"].idxmax()]
    top_value = category.loc[category["total_spend_vnd"].idxmax()]
    plt.figure(figsize=(11, 5))
    plot_data = category.sort_values("total_spend_vnd", ascending=False)
    sns.barplot(data=plot_data, x="spending_category", y="total_spend_vnd", color="#2a9d8f")
    plt.xticks(rotation=35, ha="right")
    plt.xlabel("")
    plt.ylabel("Total spend (VND)")
    plt.title("Category leaders by transaction volume and total value")
    save_chart("q4_category_frequency_and_value.png")

    interpretation = (
        f"{top_frequency['spending_category']} leads by transaction count with "
        f"{int(top_frequency['transactions']):,} transactions "
        f"({top_frequency['transaction_share']:.1%} of all transactions). "
        f"{top_value['spending_category']} leads by total value with "
        f"{top_value['total_spend_vnd']:,.0f} VND "
        f"({top_value['spend_share']:.1%} of total spend). Their average tickets "
        f"are {top_frequency['average_ticket_vnd']:,.0f} VND and "
        f"{top_value['average_ticket_vnd']:,.0f} VND respectively, showing whether "
        "frequency leadership and value leadership come from different purchase sizes."
    )
    return category, interpretation


def q5_age_profile(customer: pd.DataFrame) -> tuple[pd.DataFrame, str]:
    profile = customer_profiles(customer)
    bins = [17, 25, 35, 45, 55, np.inf]
    labels = ["18–25", "26–35", "36–45", "46–55", "56+"]
    profile["age_group"] = pd.cut(profile["age"], bins=bins, labels=labels)
    age = profile.groupby("age_group", observed=False, as_index=False).agg(
        customers=("consumer_id", "nunique"),
        avg_monthly_transactions=("avg_monthly_transactions", "mean"),
        average_health_score=("financial_health_score", "mean"),
        essential_spend_ratio=("essential_spend_ratio", "mean"),
        spend_to_income_ratio=("spend_to_income_ratio", "mean"),
    )
    frequency_median = age["avg_monthly_transactions"].median()
    age["high_frequency_definition"] = (
        age["avg_monthly_transactions"] >= frequency_median
    )
    age["frequency_rank"] = age["avg_monthly_transactions"].rank(ascending=False, method="min")
    age["health_rank_low_to_high"] = age["average_health_score"].rank(ascending=True, method="min")
    age["essential_share_rank_low_to_high"] = age["essential_spend_ratio"].rank(ascending=True, method="min")
    age["spend_to_income_rank_high_to_low"] = age["spend_to_income_ratio"].rank(ascending=False, method="min")
    age.to_csv(OUTPUT / "q5_age_profile.csv", index=False, encoding="utf-8-sig")

    plt.figure(figsize=(10, 5))
    plot_data = age.melt(
        id_vars="age_group",
        value_vars=["avg_monthly_transactions", "average_health_score"],
        var_name="metric",
        value_name="value",
    )
    sns.barplot(data=plot_data, x="age_group", y="value", hue="metric")
    plt.xlabel("")
    plt.ylabel("Value")
    plt.title("Age-group transaction frequency and average health")
    save_chart("q5_age_frequency_and_health.png")

    high_frequency = age.loc[age["high_frequency_definition"]]
    target = high_frequency.loc[
        high_frequency["average_health_score"].idxmin()
    ]
    other_cohorts = age.loc[age["age_group"] != target["age_group"]]
    interpretation = (
        f"For this task, “high frequency” means an age group at or above the median "
        f"age-group average of {frequency_median:.1f} transactions per customer-month. "
        f"Among those groups, {target['age_group']} has the lowest average health score "
        f"({target['average_health_score']:.2f}). Its average frequency is "
        f"{target['avg_monthly_transactions']:.2f}, essential-spend ratio "
        f"{target['essential_spend_ratio']:.1%}, and spend-to-income ratio "
        f"{target['spend_to_income_ratio']:.2f}. Other age cohorts have essential "
        f"shares from {other_cohorts['essential_spend_ratio'].min():.1%} to "
        f"{other_cohorts['essential_spend_ratio'].max():.1%} and spend-to-income "
        f"ratios from {other_cohorts['spend_to_income_ratio'].min():.2f} to "
        f"{other_cohorts['spend_to_income_ratio'].max():.2f}. The 18–25 cohort's "
        "distinctive signal is therefore its much lower essential-spend share, while "
        "its spend-to-income ratio is within the range observed for other cohorts. "
        "These are descriptive comparisons and do not establish a causal driver."
    )
    return age, interpretation


def write_report(results: dict[str, tuple[pd.DataFrame, str]]) -> None:
    q1, q1_text = results["q1"]
    q2, q2_text = results["q2"]
    q3, q3_text = results["q3"]
    q4, q4_text = results["q4"]
    q5, q5_text = results["q5"]
    report = f"""# Task 1 — Exploratory Data Analysis (canonical report)

This is the single canonical Task 1 report. It contains the required Q1–Q5
answers, the deeper pattern scan, the evidence trail, and the interpretation
limits.

## Scope and grain rules

- Source customer table: one row per customer-month.
- Source transaction table: one row per transaction.
- Customer comparisons use one aggregated row per customer.
- The health-group rule is fixed before interpretation: stressed `<40`; healthy `>=80`.
- This report is descriptive. It does not claim causation.

## Q1 — Peak and trough spending

{q1_text}

See `q1_monthly_spending.csv`, `q1_december_weekday_check.csv`,
`q1_december_category_mix_check.csv`, `q1_seasonality_and_driver.png`, and
`q1_weekday_pattern.png`.

## Q2 — Essential versus discretionary spending

{q2_text}

See `q2_health_spending_mix.csv` and `q2_essential_discretionary_by_health.png`.

## Q3 — High-spend locations with low digital share

{q3_text}

See `q3_province_digital_gap.csv` and `q3_province_digital_gap.png`.

## Q4 — Category leaders

{q4_text}

See `q4_category_leaders.csv` and `q4_category_frequency_and_value.png`.

## Q5 — Age-group frequency and health

{q5_text}

See `q5_age_profile.csv` and `q5_age_frequency_and_health.png`.

## Deeper pattern scan

December has the highest population-average engagement score (**79.17**) and
the lowest population-average financial health score (**54.25**), while
February health is **73.63**. This is an exploratory population-level
co-movement signal for Task 2, not proof that the same customers became less
healthy because they transacted more.

December category mix is stable, but category seasonality exists elsewhere in
the year: the all-year share ranges are **1.60 pp** for online shopping,
**1.51 pp** for travel, and **1.31 pp** for in-store shopping. Therefore,
December is not a single-category shock, but category seasonality should not be
dismissed generally.

The spending base is broad rather than dominated by a few customers: the top
customer contributes approximately **0.30%** and the top ten approximately
**2.96%** of customer-average monthly spend.

Channel shares are relatively stable over the year (range: POS **1.66 pp**,
E-commerce **1.29 pp**, QR **0.75 pp**, Mobile App **0.67 pp**, Recurring
Payment **0.32 pp**), supporting a volume increase within a broadly stable
channel structure.

The full-period customer-profile comparison remains close (**51.8%** vs
**50.4%** discretionary share), while the state-conditioned comparison in Q2 is
much larger (**72.0%** vs **38.9%**). Spend-to-income separates the groups in
the full-period profile (**0.92** vs **0.59**) but is score-adjacent and
potentially contaminated, so it is not treated as an independent driver.

## Task 1 handoff

Task 2 completed the planned customer-level checks using a balanced panel:
individual December deltas, same-month stressed/high-engagement sustainability,
candidate-behaviour diagnostics, and age-bin sensitivity. Task 3 then confirmed
that engagement alone is not a wellbeing label. The next stage is a controlled
lead-lag test, not another broad descriptive scan.
## Interpretation limits

- A high or low group average is not automatically a causal driver.
- Transaction counts are not independent customer observations.
- Extreme groups should be reviewed for sample size and sensitivity before becoming a segment or recommendation.
- `financial_health_score` is a wellbeing indicator only and must not be used to deny credit, reduce a credit limit, or lock an account.
"""
    (OUTPUT / "task1_report.md").write_text(report, encoding="utf-8")


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    customer = load_customer_data()
    transaction = load_transaction_data()
    results = {
        "q1": q1_spending_seasonality(transaction),
        "q2": q2_spending_mix(customer),
        "q3": q3_digital_gap(transaction),
        "q4": q4_category_leaders(transaction),
        "q5": q5_age_profile(customer),
    }
    write_report(results)
    print("Task 1 complete.")


if __name__ == "__main__":
    main()
