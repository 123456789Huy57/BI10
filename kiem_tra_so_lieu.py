"""Tính lại các con số chính từ bảng khách hàng theo tháng và so với báo cáo trong outputs/.

Chỉ cần consumer_financial_health_engagement_2025.csv, không cần file giao dịch.
Chạy: python kiem_tra_so_lieu.py
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
STRESSED, HEALTHY = 40, 80


def discretionary_share(data: pd.DataFrame, rows: pd.Series) -> float:
    """Trung bình theo từng khách trước, rồi mới trung bình giữa các khách."""
    return data[rows].groupby("consumer_id")["discretionary_spend_ratio"].mean().mean()


def joint_months(panel: pd.DataFrame, threshold: float) -> pd.Series:
    joint = (panel["financial_health_score"] < STRESSED) & (panel["engagement_score"] >= threshold)
    return joint.groupby(panel["consumer_id"]).sum()


def main() -> None:
    data = pd.read_csv(ROOT / "consumer_financial_health_engagement_2025.csv")
    month = pd.to_datetime(data["analysis_month"]).dt.month
    health = data["financial_health_score"]
    months = data.groupby("consumer_id")["analysis_month"].nunique()
    panel = data[data["consumer_id"].isin(months[months >= 10].index)]

    by_month = data.groupby(month).agg(
        spend=("total_spend_vnd", "sum"), tx=("transaction_count", "sum"), customers=("consumer_id", "nunique"),
        health=("financial_health_score", "mean"), engagement=("engagement_score", "mean"),
    )
    joint = joint_months(panel, 70)
    ticket = by_month["spend"] / by_month["tx"]

    checks = [
        ("Khách trong dữ liệu gốc", 999, data["consumer_id"].nunique(), 0),
        ("Khách có từ 10 tháng trở lên", 908, panel["consumer_id"].nunique(), 0),
        ("Giao dịch tháng 12", 280598, by_month.loc[12, "tx"], 0),
        ("Giao dịch tháng 2", 97657, by_month.loc[2, "tx"], 0),
        ("Tỷ trọng chi tiêu tháng 12 (%)", 15.0, by_month.loc[12, "spend"] / by_month["spend"].sum() * 100, 0.05),
        ("Giá trị mỗi giao dịch, T12 so với T2 (%)", -2.6, (ticket[12] / ticket[2] - 1) * 100, 0.05),
        ("Sức khỏe tài chính tháng 12", 54.25, by_month.loc[12, "health"], 0.005),
        ("Tương tác tháng 12", 79.17, by_month.loc[12, "engagement"], 0.005),
        ("Chi tiêu không thiết yếu, tháng căng thẳng (%)", 72.0, discretionary_share(data, health < STRESSED) * 100, 0.05),
        ("Chi tiêu không thiết yếu, tháng khỏe (%)", 38.9, discretionary_share(data, health >= HEALTHY) * 100, 0.05),
        ("Khách từng vừa căng thẳng vừa tương tác cao", 64, (joint >= 1).sum(), 0),
        ("Trong đó lặp lại từ 2 tháng", 14, (joint >= 2).sum(), 0),
        ("Trong đó chỉ 1 tháng", 50, (joint == 1).sum(), 0),
    ]
    failed = 0
    for name, reported, actual, tolerance in checks:
        ok = abs(actual - reported) <= tolerance + 1e-9
        failed += not ok
        print(f"{'KHỚP' if ok else 'LỆCH':5} {name}: báo cáo {reported}, tính lại {actual:.2f}")

    print("\nĐổi ngưỡng tương tác cao (giữ sức khỏe < 40):")
    for threshold in (70, 75, 80, panel["engagement_score"].quantile(0.75)):
        joint = joint_months(panel, threshold)
        share = (panel["engagement_score"] >= threshold).mean()
        print(f"  >= {threshold:.1f}: phủ {share:.1%} số tháng, {(joint >= 1).sum()} khách, {(joint >= 2).sum()} lặp lại")
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
