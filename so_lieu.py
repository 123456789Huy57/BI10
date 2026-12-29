"""Đọc bảng khách hàng theo tháng và tính các con số dùng chung.

`kiem_tra_so_lieu.py` và `dung_bang_phan_tich.py` cùng gọi file này, nên số trong
báo cáo và số trên bảng phân tích không thể lệch nhau.
"""

import calendar
import math
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "consumer_financial_health_engagement_2025.csv"
TIERS_FILE = ROOT / "outputs" / "task5" / "task5_customer_tiers.csv"

# Ngưỡng nhóm đã chốt (AGENT_HANDOFF_BI10_TEAM4WARD.md, mục 4).
STRESSED, HEALTHY = 40, 80
HIGH_ENGAGEMENT = 70
MIN_MONTHS = 10
SCORES = ["engagement_score", "financial_health_score"]


def load() -> pd.DataFrame:
    data = pd.read_csv(DATA_FILE)
    data["month"] = pd.to_datetime(data["analysis_month"]).dt.month
    return data


def balanced_panel(data: pd.DataFrame) -> pd.DataFrame:
    """Khách có dữ liệu từ 10 tháng trở lên."""
    months = data.groupby("consumer_id")["month"].nunique()
    return data[data["consumer_id"].isin(months[months >= MIN_MONTHS].index)]


def segments() -> pd.Series:
    """Nhóm hành vi của từng khách, lấy từ kết quả Task 4 và Task 5."""
    tiers = pd.read_csv(TIERS_FILE, encoding="utf-8-sig")
    return tiers.set_index("consumer_id")["business_segment"]


def monthly(data: pd.DataFrame) -> pd.DataFrame:
    table = data.groupby("month").agg(
        customers=("consumer_id", "nunique"),
        transactions=("transaction_count", "sum"),
        spend=("total_spend_vnd", "sum"),
        engagement=("engagement_score", "mean"),
        health=("financial_health_score", "mean"),
    )
    table["ticket"] = table["spend"] / table["transactions"]
    return table


def discretionary_share(data: pd.DataFrame, rows: pd.Series) -> float:
    """Trung bình theo từng khách trước, rồi mới trung bình giữa các khách."""
    return data[rows].groupby("consumer_id")["discretionary_spend_ratio"].mean().mean()


def joint_months(panel: pd.DataFrame, threshold: float) -> pd.Series:
    """Số tháng mỗi khách vừa căng thẳng vừa tương tác cao."""
    joint = (panel["financial_health_score"] < STRESSED) & (panel["engagement_score"] >= threshold)
    return joint.groupby(panel["consumer_id"]).sum()


def engagement_thresholds(panel: pd.DataFrame) -> list[float]:
    """Ngưỡng trong báo cáo, hai mức ở giữa, và phân vị 75 mà Task 2.py đang dùng."""
    return [HIGH_ENGAGEMENT, 75, 80, round(float(panel["engagement_score"].quantile(0.75)), 1)]


def customer_scores(panel: pd.DataFrame) -> pd.DataFrame:
    """Mỗi khách một dòng: hai điểm trung bình cả năm."""
    return panel.groupby("consumer_id")[SCORES].mean()


def spearman(table: pd.DataFrame) -> float:
    ranks = table.rank()
    return ranks.iloc[:, 0].corr(ranks.iloc[:, 1])


def monthly_correlations(panel: pd.DataFrame) -> list[float]:
    """Spearman giữa hai điểm, tính riêng trong từng tháng."""
    return [spearman(month[SCORES]) for _, month in panel.groupby("month")]


def around_own_mean(panel: pd.DataFrame, columns: list[str] = SCORES) -> pd.DataFrame:
    """Mỗi tháng của khách lệch bao nhiêu so với trung bình của chính khách đó."""
    return panel[columns] - panel.groupby("consumer_id")[columns].transform("mean")


def partial_spearman(table: pd.DataFrame) -> float:
    """Tương quan hạng của hai cột đầu khi giữ nguyên cột thứ ba."""
    r = table.rank().corr().to_numpy()
    return (r[0, 1] - r[0, 2] * r[1, 2]) / math.sqrt((1 - r[0, 2] ** 2) * (1 - r[1, 2] ** 2))


def within_customer(panel: pd.DataFrame) -> dict[str, float]:
    """Trong cùng một khách, tháng tương tác cao hơn có đi kèm sức khỏe thấp hơn không."""
    own = around_own_mean(panel)
    above = own["engagement_score"] > 0
    means = panel["financial_health_score"].groupby([panel["consumer_id"], above]).mean().unstack()
    return {
        "all": spearman(own),
        "without_december": spearman(around_own_mean(panel[panel["month"] != 12])),
        "without_month_level": spearman(own - own.groupby(panel["month"]).transform("mean")),
        "same_spend_income": partial_spearman(around_own_mean(panel, [*SCORES, "spend_to_income_ratio"])),
        "health_above": means[True].mean(),
        "health_below": means[False].mean(),
        "customers_lower": (means[True] < means[False]).mean() * 100,
    }


def fisher_range(correlation: float, customers: int) -> tuple[float, float]:
    """Khoảng 95% của hệ số tương quan, đổi qua thang Fisher z."""
    center, margin = math.atanh(correlation), 1.96 / math.sqrt(customers - 3)
    return math.tanh(center - margin), math.tanh(center + margin)


def ever_stressed(panel: pd.DataFrame) -> int:
    """Số khách có ít nhất một tháng căng thẳng, không xét tương tác."""
    return int((panel.groupby("consumer_id")["financial_health_score"].min() < STRESSED).sum())


def spend_income_link(data: pd.DataFrame) -> float:
    """Spearman giữa tỷ lệ chi trên thu nhập và điểm sức khỏe, mỗi dòng là một khách trong một tháng."""
    return spearman(data[["spend_to_income_ratio", "financial_health_score"]])


def days_in_months(year: int = 2025) -> list[int]:
    return [calendar.monthrange(year, month)[1] for month in range(1, 13)]
