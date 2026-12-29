"""So cách chia 3 nhóm trong báo cáo với cách chia nhiều nhóm hơn.

Bổ sung ngày 29/12/2026, không có trong báo cáo của nhóm. Dùng đúng hàm K-Means trong `Task 4.py`.
Chạy: python so_sanh_so_nhom.py          ghi outputs/task4/task4_so_sanh_so_nhom.csv, khoảng một phút
"""

import importlib.util
from functools import cache

import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_rand_score, silhouette_score

import so_lieu as sl

OUTPUT = sl.ROOT / "outputs" / "task4" / "task4_so_sanh_so_nhom.csv"
GROUP_COUNTS = (3, 4, 5, 6)
RESAMPLES = 200


@cache
def task4():
    """`Task 4.py` có dấu cách trong tên nên không import thẳng được."""
    spec = importlib.util.spec_from_file_location("task4", sl.ROOT / "Task 4.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@cache
def customers(first_month: int = 1, last_month: int = 12) -> pd.DataFrame:
    """Mỗi khách một dòng, tính trên các tháng được chọn của 908 khách trong báo cáo."""
    panel = task4().load_panel()
    return task4().build_customer_dataset(panel[panel["analysis_month"].dt.month.between(first_month, last_month)])


def split(table: pd.DataFrame, groups: int) -> tuple[np.ndarray, np.ndarray]:
    _, values, _ = task4().validate_and_scale(table)
    return values, task4().kmeans_pp(values, groups, task4().RANDOM_STATE)[0]


def most_stressed_group(table: pd.DataFrame, labels: np.ndarray) -> np.ndarray:
    """Nhóm có tỷ lệ khách từng căng thẳng cao nhất."""
    share = (table["stressed_months"] > 0).groupby(labels).mean()
    return labels == share.idxmax()


def compare(groups: int) -> dict[str, float]:
    table = customers()
    values, labels = split(table, groups)
    group = most_stressed_group(table, labels)
    return {
        "k": groups,
        "silhouette": round(float(silhouette_score(values, labels)), 3),
        "nhom_nho_nhat": int(np.bincount(labels).min()),
        "nhom_cang_thang_nhat": int(group.sum()),
        "tung_cang_thang_trong_nhom": int((table["stressed_months"] > 0)[group].sum()),
    }


def stability(groups: int) -> float:
    """ARI trung bình khi lấy mẫu lại khách. Đổi theo hạt giống ngẫu nhiên, nên chỉ đọc tới một chữ số thập phân."""
    values, labels = split(customers(), groups)
    rng = np.random.default_rng(42)
    scores = []
    for seed in range(RESAMPLES):
        sample = values[rng.integers(0, len(values), len(values))]
        _, centers, _, _ = task4().kmeans_pp(sample, groups, seed, n_init=5)
        nearest = ((values[:, None, :] - centers[None, :, :]) ** 2).sum(2).argmin(1)
        scores.append(adjusted_rand_score(labels, nearest))
    return float(np.mean(scores))


def find_later_stress() -> dict[str, int]:
    """Chọn khách bằng tháng 1–6, xem ai căng thẳng ở tháng 7–12. Hai cách lấy cùng số khách."""
    early, late = customers(1, 6), customers(7, 12)
    stressed_later = early["consumer_id"].isin(late.loc[late["stressed_months"] > 0, "consumer_id"])
    _, labels = split(early, 6)
    group = most_stressed_group(early, labels)
    lowest = early["mean_health"].rank(method="first") <= group.sum()
    return {
        "chon": int(group.sum()),
        "cang_thang_nua_sau": int(stressed_later.sum()),
        "bat_duoc_kmeans": int(stressed_later[group].sum()),
        "bat_duoc_diem_suc_khoe": int(stressed_later[lowest].sum()),
    }


def main() -> None:
    table = pd.DataFrame([{**compare(k), "ari_lay_mau_lai": round(stability(k), 1)} for k in GROUP_COUNTS])
    table.to_csv(OUTPUT, index=False, encoding="utf-8")
    print(table.to_string(index=False))
    print(find_later_stress())


if __name__ == "__main__":
    main()
