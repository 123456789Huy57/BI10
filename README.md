# BI10, Team 4ward

Bài phân tích của Team 4ward cho vòng 1 BI10. Ngân hàng ITB trong đề bài muốn hiểu chi tiêu, mức tương tác và sức khỏe tài chính của khách để hỗ trợ đúng người.

Dữ liệu là dữ liệu tổng hợp: 999 khách, 12 tháng năm 2025. Không có khách hàng thật.

[Mở bảng phân tích tương tác](https://portfolio-nqh-alpha.vercel.app/demo/bi10), hoặc tải repo rồi mở `bang_phan_tich/index.html` bằng trình duyệt. Trang có bộ lọc theo tháng, theo nhóm khách và theo ngưỡng tương tác.

## Kết quả chính

**Tương tác cao không có nghĩa là tài chính khỏe.** Lấy trung bình cả năm của 908 khách thì hai điểm gần như không liên quan (Spearman -0,06). Trong cùng một khách, tháng tương tác cao hơn thường là tháng sức khỏe tài chính thấp hơn (-0,38). Tháng 12 có mức tương tác cao nhất năm (79,17) và sức khỏe tài chính thấp nhất năm (54,25).

| Câu hỏi | Kết quả |
|---|---|
| Vì sao chi tiêu tháng 12 cao nhất? | Số giao dịch tăng 187,3% so với tháng 2. Số khách gần như không đổi, giá trị mỗi giao dịch giảm 2,6% |
| Tháng căng thẳng khác gì tháng khỏe? | Chi tiêu không thiết yếu chiếm 72,0% ở tháng căng thẳng, 38,9% ở tháng khỏe |
| Ai cần hỗ trợ trước? | 64 khách từng vừa căng thẳng vừa tương tác cao. 14 khách bị lặp lại từ 2 tháng, 50 khách chỉ bị 1 tháng |
| Khách chia thành mấy nhóm? | 3 nhóm theo hành vi (339, 193 và 376 khách). Điểm sức khỏe trung bình của 3 nhóm gần bằng nhau |

Tính theo ngày thì mức tăng của tháng 12 là 159,5%, vì tháng 2 chỉ có 28 ngày.

Căng thẳng là tháng có `financial_health_score` dưới 40, khỏe là từ 80, tương tác cao là `engagement_score` từ 70.

![Giao dịch, tương tác và sức khỏe tài chính theo tháng](outputs/tong_quan_12_thang.png)

Hai đường điểm vẽ trên trục từ 40 đến 90. Số lấy từ `outputs/task1/deep_monthly_customer_activity.csv`.

## Nguyên tắc phân tích

- So sánh khách với khách thì mỗi khách chỉ tính một dòng, không coi 12 tháng của một người là 12 người.
- Kết quả là mối liên hệ, không kết luận nguyên nhân.
- Điểm sức khỏe tài chính không được dùng để duyệt, từ chối hay giới hạn tín dụng.
- Một tháng căng thẳng chưa đủ để can thiệp mạnh. Phải xem có lặp lại không.

## Cách làm việc với AI

Nhóm làm phần phân tích và slide cùng AI agent. Các file dưới đây ghi lại phạm vi, ngưỡng và những điều không được kết luận, để phiên làm việc sau không tự đổi.

- [`AGENT_HANDOFF_BI10_TEAM4WARD.md`](AGENT_HANDOFF_BI10_TEAM4WARD.md): file bàn giao cho agent tiếp theo. Mục 4 là ngưỡng cố định, mục 14 là các lỗi đã sửa, mục 15 là giới hạn.
- [`analysis_prompts_and_slide_map.md`](analysis_prompts_and_slide_map.md): prompt cho từng task và slide tương ứng.
- `slides_*.md`, `TASK*_SLIDE_PROMPT.md`: prompt làm slide, kèm số liệu được phép dùng.

Hai lỗi đã được phát hiện và sửa trong quá trình đó:

1. Bản đầu của Task 1, câu 2 coi các tháng lặp lại của cùng một khách là các khách độc lập. Kiểm định đã được làm lại theo từng khách.
2. Bản đầu của Task 4 phân tích độ trễ (lead-lag), trong khi đề yêu cầu phân nhóm khách. Phần này đã được thay bằng K-Means.

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `Task 1.py` đến `Task 5.py` | Mã phân tích của từng task |
| `outputs/task1` đến `outputs/task5` | Báo cáo, bảng số và biểu đồ. Mở `task*_report.md` trước |
| `so_lieu.py` | Đọc dữ liệu, ngưỡng và các phép tính dùng chung |
| `kiem_tra_so_lieu.py` | Tính lại các số chính và so với báo cáo |
| `so_sanh_so_nhom.py` | So chia 3 nhóm với 4, 5, 6 nhóm, bằng đúng hàm của Task 4 |
| `dung_bang_phan_tich.py` | Dựng `bang_phan_tich/index.html` từ `mau.html`. Không dựng nếu số lệch với báo cáo |
| `tests/` | Kiểm tra số trên bảng phân tích |
| `data_dictionary.xlsx` | Mô tả các cột |

## Chạy lại

```bash
pip install -r requirements.txt
python kiem_tra_so_lieu.py
python "Task 3.py"
python "Task 4.py"
python "Task 5.py"
python dung_bang_phan_tich.py
```

Kiểm tra: `pip install pytest`, rồi `python -m pytest -q`.

CI trên GitHub chạy ba việc: tính lại các số, so trang phân tích với dữ liệu, và test.

## Dữ liệu

- `consumer_financial_health_engagement_2025.csv` có trong repo, mỗi dòng là một khách trong một tháng.
- File giao dịch `consumer_transactions_2025.parquet.gz` (khoảng 1,85 triệu dòng) không có trong repo. Task 1 và Task 2 cần file này; đặt nó ở thư mục gốc rồi chạy.

## Điểm cần lưu ý

Các số tới hết bảng tương quan là phần bổ sung, không có trong báo cáo của nhóm. `kiem_tra_so_lieu.py` in riêng nhóm số này.

Điểm sức khỏe tài chính đi rất sát tỷ lệ chi trên thu nhập (Spearman -0,95, theo từng khách từng tháng). Vì vậy điểm thấp ở tháng 12 chủ yếu cho thấy khách chi nhiều hơn so với thu nhập, không phải một tín hiệu riêng.

Quan hệ giữa tương tác và sức khỏe tài chính tùy vào cách so:

| Cách so (908 khách) | Spearman |
|---|---:|
| Giữa các khách, trung bình cả năm | -0,06 |
| Giữa các khách, trong từng tháng | từ -0,22 đến -0,38, cả 12 tháng đều âm |
| Trong cùng một khách, giữa các tháng | -0,38 (bỏ tháng 12 vẫn -0,38) |
| Trong cùng một khách, trừ thêm mức chung của từng tháng | -0,33 |
| Trong cùng một khách, giữ nguyên tỷ lệ chi trên thu nhập | -0,17 |

Mối liên hệ này không chỉ do tháng 12. Khi giữ nguyên tỷ lệ chi trên thu nhập, hệ số giảm hơn một nửa, nên một phần lớn đi cùng việc tháng đó khách chi nhiều hơn. Phần còn lại, -0,17, cũng chỉ là mối liên hệ, không cho biết nguyên nhân. Số -0,06 không sai, nhưng lấy trung bình cả năm đã làm mất tín hiệu theo tháng.

Hệ số -0,06 có khoảng 95% từ -0,12 đến 0,01, tính bằng phép đổi Fisher z trên 908 khách. Trong 69 khách từng có tháng căng thẳng, 64 người đang ở mức tương tác từ 70 trở lên đúng vào tháng đó.

`Task 2.py` trong repo tính "tương tác cao" theo phân vị 75 (81,4 điểm), còn báo cáo và Task 3, 4, 5 dùng ngưỡng 70. Ngưỡng 70 phủ 92,2% số tháng nên khá rộng. Giữ ngưỡng nào là quyết định của nhóm. Số khách vừa căng thẳng vừa tương tác cao thay đổi theo ngưỡng:

| Ngưỡng tương tác | Số tháng được tính là cao | Khách từng gặp | Lặp lại từ 2 tháng |
|---:|---:|---:|---:|
| 70 (dùng trong báo cáo) | 92,2% | 64 | 14 |
| 75 | 74,6% | 59 | 12 |
| 80 | 35,1% | 45 | 6 |
| 81,4 | 25,3% | 43 | 6 |

### So sánh chia 3 nhóm và 6 nhóm

| | 3 nhóm (báo cáo) | 6 nhóm |
|---|---:|---:|
| Độ tách nhóm (silhouette, tối đa 1) | 0,230 | 0,236 |
| Độ giống nhau khi lấy mẫu lại khách (ARI, 200 lần, tối đa 1) | khoảng 0,9 | khoảng 0,8 |
| Khách từng căng thẳng trong nhóm có tỷ lệ cao nhất | 45/339 (13%) | 38/116 (33%) |

Tính chung, 69 trong 908 khách từng căng thẳng (7,6%). Nhóm giữ 3 nhóm vì dễ dùng và ít thay đổi hơn. Cái giá là không thấy riêng nhóm cần giúp. Chia 4 hay 5 nhóm cũng chưa tách rõ (42/215 và 40/190). Chia 6 nhóm tách được vì điểm sức khỏe tài chính cũng là một biến đầu vào của K-Means.

Vì vậy K-Means ở đây chỉ để mô tả thói quen, không để tìm người cần hỗ trợ. Thử chọn 136 khách bằng dữ liệu tháng 1–6 rồi xem 38 khách căng thẳng ở tháng 7–12: điểm sức khỏe trung bình bắt được 24, K-Means 6 nhóm bắt được 22. Cách đơn giản không kém, nên dùng thẳng điểm sức khỏe.

Slide đã nộp ghi "Three stable behavioural segments". Chữ "stable" chỉ đúng khi đổi hạt giống ngẫu nhiên, nên báo cáo Task 4 đã bỏ chữ này. Các file prompt làm slide giữ nguyên như lúc nộp. Chạy lại phần so sánh: `python so_sanh_so_nhom.py`.

## Thay đổi

- 29/12/2026: sửa kết luận về tương quan. Bản trước chỉ nêu số trung bình cả năm (-0,06), giờ thêm cách so theo tháng và trong cùng một khách. Thêm phần so 3 nhóm với 6 nhóm, bỏ chữ "stable". Làm cùng AI, sau khi nộp bài.
- 25/12/2026, vòng sau: thêm phần số bổ sung ở trên, cột giao dịch mỗi ngày trong bảng 12 tháng, và CI. Làm cùng AI. Ngưỡng và số trong báo cáo giữ nguyên.
- 25/12/2026: thêm bảng phân tích tương tác và test. Phần này không có trong bài gốc và làm cùng AI. Kết quả và ngưỡng của nhóm giữ nguyên.
