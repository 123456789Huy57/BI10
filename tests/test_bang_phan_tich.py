"""Số trên bảng phân tích phải khớp báo cáo, và không có dữ liệu của từng khách."""

import json
import re
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import dung_bang_phan_tich as page
import so_lieu as sl
from kiem_tra_so_lieu import build_checks, matches


@pytest.fixture(scope="module")
def data():
    return sl.load()


@pytest.fixture(scope="module")
def payload(data):
    return page.build_payload(data)


def test_reported_numbers_still_hold(data):
    assert [check[0] for check in build_checks(data) if not matches(check)] == []


def test_committed_page_is_up_to_date(payload):
    assert page.OUTPUT.read_text(encoding="utf-8") == page.render(payload)


def test_page_holds_no_customer_rows(data):
    html = page.OUTPUT.read_text(encoding="utf-8")
    assert not any(consumer in html for consumer in data["consumer_id"].unique())
    embedded = json.loads(re.search(r'id="data">(.*?)</script>', html).group(1))
    smallest = min(row[0] for months in embedded["months"] for row in months)
    assert smallest > 100


def test_page_needs_no_other_file():
    html = page.OUTPUT.read_text(encoding="utf-8")
    assert not re.search(r'<script[^>]+src=|<link[^>]+href="(?!data:)|url\(', html)


def test_groups_add_up_to_the_panel(data, payload):
    panel = sl.monthly(sl.balanced_panel(data))
    for month in range(12):
        assert sum(group[month][1] for group in payload["months"][1:]) == panel.iloc[month]["transactions"]
    assert sum(row[0] for row in payload["segments"]) == 908


def test_segments_match_the_task_4_report(payload):
    report = pd.read_csv(sl.ROOT / "outputs" / "task4" / "task4_cluster_profiles.csv", encoding="utf-8-sig")
    for row, reported in zip(payload["segments"], report.itertuples()):
        assert reported.business_segment == page.SEGMENTS[payload["segments"].index(row)]
        assert (row[0], row[5]) == (reported.customers, reported.stressed_customers)
        assert (row[3], row[4]) == (round(reported.mean_engagement, 1), round(reported.mean_health, 1))
        assert (row[1], row[2]) == (round(reported.mean_transaction_count), round(reported.mean_discretionary_share * 100, 1))


def test_thresholds(payload):
    rows = [(row["value"], row["coverage"], row["ever"], row["repeat"]) for row in payload["thresholds"]]
    assert rows == [(70, 92.2, 64, 14), (75, 74.6, 59, 12), (80, 35.1, 45, 6), (81.4, 25.3, 43, 6)]
    for row in payload["thresholds"]:
        assert [sum(column) for column in zip(*row["groups"])] == [row["ever"], row["repeat"]]


def test_sentences_written_in_the_template(data, payload):
    for months in payload["months"]:  # "Ở nhóm khách nào, tháng 12 cũng..."
        assert max(range(12), key=lambda m: months[m][1]) == 11
        assert min(range(12), key=lambda m: months[m][4]) == 11
    assert max(range(12), key=lambda m: payload["months"][0][m][3]) == 11
    for _, month in data.groupby("month"):  # "Nếu xét trong cùng một tháng..."
        assert sl.spearman(month[["engagement_score", "financial_health_score"]]) < 0


def test_template_slots_are_checked(monkeypatch, tmp_path, payload):
    broken = tmp_path / "mau.html"
    broken.write_text("<p>thiếu chỗ chèn</p>", encoding="utf-8")
    monkeypatch.setattr(page, "TEMPLATE", broken)
    with pytest.raises(SystemExit):
        page.render(payload)
