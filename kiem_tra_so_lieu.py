"""Tính lại các con số chính từ bảng khách hàng theo tháng và so với báo cáo trong outputs/.

Chỉ cần consumer_financial_health_engagement_2025.csv, không cần file giao dịch.
Chạy: python kiem_tra_so_lieu.py
"""

import pandas as pd

import so_lieu as sl
import so_sanh_so_nhom as so_nhom

Check = tuple[str, float, float, float]  # tên, số trong báo cáo, số tính lại, sai số cho phép


def build_checks(data: pd.DataFrame) -> list[Check]:
    panel = sl.balanced_panel(data)
    by_month = sl.monthly(data)
    joint = sl.joint_months(panel, sl.HIGH_ENGAGEMENT)
    health, ticket, spend = data["financial_health_score"], by_month["ticket"], by_month["spend"]
    return [
        ("Khách trong dữ liệu gốc", 999, data["consumer_id"].nunique(), 0),
        ("Khách có từ 10 tháng trở lên", 908, panel["consumer_id"].nunique(), 0),
        ("Giao dịch tháng 12", 280598, by_month.loc[12, "transactions"], 0),
        ("Giao dịch tháng 2", 97657, by_month.loc[2, "transactions"], 0),
        ("Tỷ trọng chi tiêu tháng 12 (%)", 15.0, spend[12] / spend.sum() * 100, 0.05),
        ("Giá trị mỗi giao dịch, T12 so với T2 (%)", -2.6, (ticket[12] / ticket[2] - 1) * 100, 0.05),
        ("Sức khỏe tài chính tháng 12", 54.25, by_month.loc[12, "health"], 0.005),
        ("Tương tác tháng 12", 79.17, by_month.loc[12, "engagement"], 0.005),
        ("Tương quan tương tác và sức khỏe, theo khách", -0.06, sl.spearman(sl.customer_scores(panel)), 0.005),
        ("Chi tiêu không thiết yếu, tháng căng thẳng (%)", 72.0, sl.discretionary_share(data, health < sl.STRESSED) * 100, 0.05),
        ("Chi tiêu không thiết yếu, tháng khỏe (%)", 38.9, sl.discretionary_share(data, health >= sl.HEALTHY) * 100, 0.05),
        ("Khách từng vừa căng thẳng vừa tương tác cao", 64, (joint >= 1).sum(), 0),
        ("Trong đó lặp lại từ 2 tháng", 14, (joint >= 2).sum(), 0),
        ("Trong đó chỉ 1 tháng", 50, (joint == 1).sum(), 0),
    ]


def build_extra_checks(data: pd.DataFrame) -> list[Check]:
    """Số bổ sung ngày 25 và 29/12/2026 để đọc kết quả cho đúng. Không có trong báo cáo của nhóm."""
    panel = sl.balanced_panel(data)
    customers = sl.customer_scores(panel)
    low, high = sl.fisher_range(sl.spearman(customers), len(customers))
    months, within = sl.monthly_correlations(panel), sl.within_customer(panel)
    three, six, later = so_nhom.compare(3), so_nhom.compare(6), so_nhom.find_later_stress()
    per_day = sl.monthly(data)["transactions"] / sl.days_in_months()
    return [
        ("Khoảng 95% của hệ số -0,06, đầu dưới", -0.12, low, 0.005),
        ("Khoảng 95% của hệ số -0,06, đầu trên", 0.01, high, 0.005),
        ("Khách từng có tháng căng thẳng", 69, sl.ever_stressed(panel), 0),
        ("Tỷ lệ chi trên thu nhập và điểm sức khỏe, theo khách từng tháng", -0.95, sl.spend_income_link(data), 0.005),
        ("Giao dịch mỗi ngày, T12 so với T2 (%)", 159.5, (per_day[12] / per_day[2] - 1) * 100, 0.05),
        ("Tương quan trong từng tháng, thấp nhất", -0.38, min(months), 0.005),
        ("Tương quan trong từng tháng, cao nhất", -0.22, max(months), 0.005),
        ("Tương quan trong cùng một khách", -0.38, within["all"], 0.005),
        ("Trong cùng một khách, bỏ tháng 12", -0.38, within["without_december"], 0.005),
        ("Trong cùng một khách, trừ mức chung của từng tháng", -0.33, within["without_month_level"], 0.005),
        ("Trong cùng một khách, giữ nguyên tỷ lệ chi trên thu nhập", -0.17, within["same_spend_income"], 0.005),
        ("Sức khỏe ở tháng tương tác trên mức quen của khách", 63.5, within["health_above"], 0.05),
        ("Sức khỏe ở tháng tương tác dưới mức quen của khách", 68.6, within["health_below"], 0.05),
        ("Số khách có sức khỏe thấp hơn ở tháng tương tác trên mức quen (%)", 84, within["customers_lower"], 0.5),
        ("Silhouette khi chia 3 nhóm", 0.230, three["silhouette"], 0.0005),
        ("Silhouette khi chia 6 nhóm", 0.236, six["silhouette"], 0.0005),
        ("Chia 3 nhóm: khách trong nhóm căng thẳng nhất", 339, three["nhom_cang_thang_nhat"], 0),
        ("Chia 3 nhóm: từng căng thẳng trong nhóm đó", 45, three["tung_cang_thang_trong_nhom"], 0),
        ("Chia 6 nhóm: khách trong nhóm căng thẳng nhất", 116, six["nhom_cang_thang_nhat"], 0),
        ("Chia 6 nhóm: từng căng thẳng trong nhóm đó", 38, six["tung_cang_thang_trong_nhom"], 0),
        ("Khách căng thẳng ở nửa cuối năm", 38, later["cang_thang_nua_sau"], 0),
        ("Bắt được khi chọn 136 khách bằng K-Means 6 nhóm, tháng 1–6", 22, later["bat_duoc_kmeans"], 0),
        ("Bắt được khi chọn 136 khách bằng điểm sức khỏe, tháng 1–6", 24, later["bat_duoc_diem_suc_khoe"], 0),
    ]


def matches(check: Check) -> bool:
    _, reported, actual, tolerance = check
    return abs(actual - reported) <= tolerance + 1e-9


def main() -> None:
    data = sl.load()
    checks, extra = build_checks(data), build_extra_checks(data)
    for title, source, group in (("Số trong báo cáo của nhóm", "báo cáo", checks), ("\nSố bổ sung, không có trong báo cáo", "đang ghi", extra)):
        print(title)
        for check in group:
            name, stated, actual, _ = check
            print(f"  {'KHỚP' if matches(check) else 'LỆCH':5} {name}: {source} {stated}, tính lại {actual:.2f}")

    panel = sl.balanced_panel(data)
    print("\nĐổi ngưỡng tương tác cao (giữ sức khỏe < 40):")
    for threshold in sl.engagement_thresholds(panel):
        joint = sl.joint_months(panel, threshold)
        share = (panel["engagement_score"] >= threshold).mean()
        print(f"  >= {threshold:.1f}: phủ {share:.1%} số tháng, {(joint >= 1).sum()} khách, {(joint >= 2).sum()} lặp lại")
    raise SystemExit(0 if all(map(matches, checks + extra)) else 1)


if __name__ == "__main__":
    main()
