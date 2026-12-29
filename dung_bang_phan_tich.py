"""Dựng bảng phân tích tương tác thành một file HTML.

    python dung_bang_phan_tich.py                      ghi bang_phan_tich/index.html
    python dung_bang_phan_tich.py --check              chỉ kiểm file đang có còn khớp dữ liệu không
    python dung_bang_phan_tich.py --out <file> --portfolio   bản đặt trên trang portfolio

Trang chỉ chứa số đã tổng hợp, không có dòng của từng khách.
"""

import argparse
import json
from pathlib import Path

import pandas as pd

import so_lieu as sl
import so_sanh_so_nhom as so_nhom
from kiem_tra_so_lieu import build_checks, build_extra_checks, matches

TEMPLATE = sl.ROOT / "bang_phan_tich" / "mau.html"
OUTPUT = sl.ROOT / "bang_phan_tich" / "index.html"
SEGMENTS = ["Lower-Activity Customers", "Digital Discretionary Enthusiasts", "High-Activity Variable Spenders"]

LATIN = ("U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,"
         "U+2212,U+2215,U+FEFF,U+FFFD")
VIETNAMESE = ("U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,"
              "U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB")
REPO_NAV = ('<a class="me" href="https://github.com/123456789Huy57/BI10">BI10, Team 4ward</a>')
PORTFOLIO_NAV = ('<a class="me" href="/">Nguyễn Quang Huy</a>'
                 '<a class="back" href="/du-an-khac#bi10" data-en="Back to BI10">Về dự án BI10</a>')


def font_css() -> str:
    face = ("@font-face{{font-family:HK;font-weight:300 800;font-display:swap;"
            "src:url(/fonts/hanken-grotesk-{0}-wght-normal.woff2) format(\"woff2\");unicode-range:{1}}}")
    return face.format("latin", LATIN) + "\n" + face.format("vietnamese", VIETNAMESE)


def month_rows(data: pd.DataFrame) -> list[list[float]]:
    """Mỗi tháng: khách, giao dịch, chi tiêu (triệu đồng), tương tác, sức khỏe."""
    return [
        [int(row.customers), int(row.transactions), round(row.spend / 1e6), round(row.engagement, 2), round(row.health, 2)]
        for row in sl.monthly(data).itertuples()
    ]


def threshold_rows(panel: pd.DataFrame, segment: pd.Series) -> list[dict]:
    rows = []
    for threshold in sl.engagement_thresholds(panel):
        joint = sl.joint_months(panel, threshold)
        group = joint.index.map(segment)
        rows.append({
            "value": threshold,
            "coverage": round((panel["engagement_score"] >= threshold).mean() * 100, 1),
            "ever": int((joint >= 1).sum()),
            "repeat": int((joint >= 2).sum()),
            "groups": [[int((joint[group == name] >= 1).sum()), int((joint[group == name] >= 2).sum())] for name in SEGMENTS],
        })
    return rows


def quartile_rows(panel: pd.DataFrame) -> list[list[float]]:
    """Chia khách thành 4 nhóm đều nhau theo điểm tương tác: số khách, tương tác, sức khỏe."""
    customers = sl.customer_scores(panel)
    quartile = pd.qcut(customers["engagement_score"], 4, labels=False)
    table = customers.groupby(quartile).agg(["mean", "size"])
    return [[int(row.iloc[1]), round(row.iloc[0], 1), round(row.iloc[2], 1)] for _, row in table.iterrows()]


def segment_rows(panel: pd.DataFrame, segment: pd.Series) -> list[list[float]]:
    """Khách, giao dịch, không thiết yếu (%), tương tác, sức khỏe, số khách từng căng thẳng.

    Lấy trung bình của từng khách trước, rồi mới trung bình cả nhóm.
    """
    columns = ["transaction_count", "discretionary_spend_ratio", "engagement_score", "financial_health_score"]
    customers = panel.groupby("consumer_id")[columns].mean()
    stressed = panel.groupby("consumer_id")["financial_health_score"].min() < sl.STRESSED
    rows = []
    for name in SEGMENTS:
        group = customers[customers.index.map(segment) == name]
        mean = group.mean()
        rows.append([len(group), round(mean.iloc[0]), round(mean.iloc[1] * 100, 1), round(mean.iloc[2], 1),
                     round(mean.iloc[3], 1), int(stressed[group.index].sum())])
    return rows


def correlation_ways(panel: pd.DataFrame) -> dict:
    """Cùng hai điểm, ba cách so cho ba kết quả."""
    months, within = sl.monthly_correlations(panel), sl.within_customer(panel)
    return {
        "months": [round(min(months), 2), round(max(months), 2)],
        "within": round(within["all"], 2),
        "withoutDecember": round(within["without_december"], 2),
        "withoutMonthLevel": round(within["without_month_level"], 2),
        "sameSpendIncome": round(within["same_spend_income"], 2),
        "healthAbove": round(within["health_above"], 1),
        "healthBelow": round(within["health_below"], 1),
        "customersLower": round(within["customers_lower"]),
    }


def group_count_rows() -> list[dict]:
    """Chia 3 nhóm và 6 nhóm. Độ ổn định đọc từ file vì phải lấy mẫu lại 200 lần."""
    saved = pd.read_csv(so_nhom.OUTPUT).set_index("k")
    return [{
        "k": k, "silhouette": float(saved.loc[k, "silhouette"]), "stability": float(saved.loc[k, "ari_lay_mau_lai"]),
        "size": int(saved.loc[k, "nhom_cang_thang_nhat"]), "stressed": int(saved.loc[k, "tung_cang_thang_trong_nhom"]),
    } for k in (3, 6)]


def build_payload(data: pd.DataFrame) -> dict:
    panel, segment = sl.balanced_panel(data), sl.segments()
    if set(segment.index) != set(panel["consumer_id"]):
        raise SystemExit("Nhóm khách trong outputs/task5 không khớp với dữ liệu. Chạy lại Task 4 và Task 5.")
    group = panel["consumer_id"].map(segment)
    health = data["financial_health_score"]
    stressed, healthy = health < sl.STRESSED, health >= sl.HEALTHY
    customers = sl.customer_scores(panel)
    correlation = sl.spearman(customers)
    return {
        "days": sl.days_in_months(),
        "months": [month_rows(data)] + [month_rows(panel[group == name]) for name in SEGMENTS],
        "thresholds": threshold_rows(panel, segment),
        "quartiles": quartile_rows(panel),
        "correlation": round(correlation, 2),
        "correlationRange": [round(end, 2) for end in sl.fisher_range(correlation, len(customers))],
        "ways": correlation_ways(panel),
        "everStressed": sl.ever_stressed(panel),
        "spendIncome": round(sl.spend_income_link(data), 2),
        "spending": [
            [round(sl.discretionary_share(data, rows) * 100, 1), int(data[rows]["consumer_id"].nunique())]
            for rows in (stressed, healthy)
        ],
        "segments": segment_rows(panel, segment),
        "groupCounts": group_count_rows(),
        "laterStress": dict(zip(("picked", "stressed", "byGroup", "byScore"), so_nhom.find_later_stress().values(), strict=True)),
    }


def render(payload: dict, portfolio: bool = False) -> str:
    slots = {
        "/*FONT*/": font_css() if portfolio else "",
        "<!--NAV-->": PORTFOLIO_NAV if portfolio else REPO_NAV,
        "/*DATA*/": json.dumps(payload, separators=(",", ":")),
    }
    page = TEMPLATE.read_text(encoding="utf-8")
    for slot, value in slots.items():
        if page.count(slot) != 1:
            raise SystemExit(f"File mẫu phải có đúng một chỗ {slot}.")
        page = page.replace(slot, value)
    return page


def main() -> None:
    parser = argparse.ArgumentParser(description="Dựng bảng phân tích tương tác BI10.")
    parser.add_argument("--out", type=Path, default=OUTPUT)
    parser.add_argument("--portfolio", action="store_true", help="dùng font và menu của trang portfolio")
    parser.add_argument("--check", action="store_true", help="không ghi, chỉ so file đang có với dữ liệu")
    args = parser.parse_args()

    data = sl.load()
    wrong = [check[0] for check in build_checks(data) + build_extra_checks(data) if not matches(check)]
    if wrong:
        raise SystemExit("Không dựng vì số không khớp: " + "; ".join(wrong))
    page = render(build_payload(data), args.portfolio)
    if args.check:
        if not args.out.exists() or args.out.read_text(encoding="utf-8") != page:
            raise SystemExit(f"{args.out} đã cũ. Chạy lại python dung_bang_phan_tich.py.")
        print(f"{args.out} khớp với dữ liệu.")
        return
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(page, encoding="utf-8")
    print(f"Đã ghi {args.out} ({len(page.encode()) / 1024:.0f} KB).")


if __name__ == "__main__":
    main()
