# TASK 2 — PHÂN TÍCH SỨC KHỎE TÀI CHÍNH

## 1. Phạm vi và population phân tích

Dữ liệu gốc có **999 khách hàng** và 12 tháng quan sát trong năm 2025. Phân tích
chính sử dụng **balanced panel**, gồm những khách hàng xuất hiện ít nhất 10 trong
12 tháng:

- Giữ lại: **908 khách hàng**.
- Loại do không đủ số tháng quan sát: **91 khách hàng**.

Balanced panel giúp hạn chế việc so sánh một khách hàng có gần đủ lịch sử với
một khách hàng chỉ xuất hiện trong vài tháng. Đây là điều kiện chọn population,
không phải cách phân nhóm stressed và healthy.

Khi so sánh đặc điểm khách hàng, mỗi khách hàng được tính một lần. Khi phân tích
trạng thái, health và engagement phải được quan sát trong cùng một customer-month.

## 2. Phân bố financial-health score

Trên 908 khách hàng balanced panel, điểm financial health trung bình khoảng
**66,37**, trung vị **66,31**. Khoảng P10–P90 là **61,32–71,96**.

Phần lớn khách hàng tập trung quanh vùng trung bình. Các trạng thái cực đoan
`<40` và `>=80` chỉ xuất hiện ở một phần nhỏ số customer-month. Vì vậy, score
không nên được diễn giải như một nhãn khách hàng cố định.

**Định nghĩa:** Mỗi khách hàng được đại diện bằng financial-health score trung
bình trong các tháng quan sát thuộc balanced panel.

## 3. Cơ cấu chi tiêu theo trạng thái financial health

Headline chính được giữ nhất quán với Task 1:

- Stressed-state months: **71,7% discretionary spending** trên balanced panel.
- Healthy-state months: **39,0% discretionary spending**.

Số này hơi khác **72,0% và 38,9%** của Task 1 vì Task 2 chỉ sử dụng 908 khách
hàng balanced panel. Khi trình bày deck chính, dùng **72,0% vs 38,9%** để giữ
một estimand thống nhất; kết quả balanced-panel được dùng như robustness check.

**Định nghĩa trạng thái:**

- Stressed-state month: `financial_health_score < 40`.
- Healthy-state month: `financial_health_score >= 80`.
- Với mỗi khách hàng, discretionary share được tính trung bình trong các tháng
  thuộc từng trạng thái. Sau đó lấy trung bình ngang bằng giữa các khách hàng.
- Một khách hàng có thể xuất hiện ở cả hai trạng thái trong các tháng khác nhau.

Sau khi loại 11 khách hàng xuất hiện ở cả hai trạng thái để tạo hai nhóm độc lập:

- Stressed: **58 khách hàng**, discretionary share **70,4%**.
- Healthy: **291 khách hàng**, discretionary share **39,1%**.
- Cohen’s d: **3,38**.
- Welch p-value: **2,42 × 10⁻³⁴**.
- Mann–Whitney p-value: **7,41 × 10⁻³¹**.

Kết quả cho thấy khác biệt state-conditioned vẫn rất lớn sau kiểm tra độ nhạy.
Đây là mối liên hệ theo trạng thái, không chứng minh chiều nhân quả.

## 4. Thay đổi trong tháng 12 ở cấp độ từng khách hàng

Với mỗi khách hàng balanced panel, tháng 12 được so sánh với mức trung bình của
chính khách hàng đó trong tháng 1–11:

- Financial-health delta trung bình: **-13,35 điểm**.
- Engagement delta trung bình: **+1,61 điểm**.
- Spearman correlation giữa hai delta: **-0,18**.
- p-value: **2,08 × 10⁻⁸**.

**Định nghĩa:** Đây là paired within-customer comparison. Mỗi khách hàng được so
với lịch sử của chính họ, thay vì so sánh hai nhóm khách hàng khác nhau.

Kết quả cho thấy trong tháng 12, health thường giảm trong khi engagement tăng
nhẹ. Mối tương quan âm có cường độ yếu. Dữ liệu không chứng minh engagement tăng
làm financial health giảm hoặc chi tiêu tháng 12 gây ra stress.

## 5. Trạng thái stressed và highly engaged

Một customer-month được xác định là stressed + highly engaged khi đồng thời:

```text
financial_health_score < 40
AND engagement_score >= 70
```

Trong 908 khách hàng balanced panel:

- Từng xuất hiện ít nhất một lần: **64 khách hàng**.
- Lặp lại ít nhất 2 tháng: **14 khách hàng**.
- Chỉ xuất hiện đúng 1 tháng: **50 khách hàng**.
- Xuất hiện trong ít nhất 50% số tháng quan sát: **0 khách hàng**.

64 khách hàng không phải một nhóm đồng nhất. Chỉ 14 người có tín hiệu lặp lại;
50 người còn lại có trạng thái tạm thời. Vì vậy, một tháng stressed không đủ để
kích hoạt biện pháp hỗ trợ cường độ cao.

**Định nghĩa persistence:** Đếm số tháng mà cùng một khách hàng đồng thời thỏa
hai threshold. Không cộng các tháng stressed và high-engagement xảy ra riêng lẻ.

## 6. Candidate behaviours và nguy cơ circular reasoning

Các biến được chia thành hai nhóm:

### Score-adjacent variables

- Spend-to-income ratio.
- Credit-utilization ratio.
- Transaction count và active days.
- Transaction recency.
- Category diversity.
- Online-spend ratio.
- Spending volatility.

Các biến này có thể đã tham gia trực tiếp hoặc gián tiếp vào việc tạo
`financial_health_score` hoặc `engagement_score`. Do công thức score không được
công bố, tương quan cao không đủ để gọi chúng là nguyên nhân độc lập.

### Transaction-derived candidates

- Digital transaction share.
- Digital-share volatility.
- Số category sử dụng.
- Số channel sử dụng.
- Monthly-spend volatility.

Các biến này được tái tạo từ transaction-level data và phù hợp hơn cho exploratory
analysis. Tuy nhiên, chúng vẫn chỉ là candidate behaviours, chưa phải causal drivers.

## 7. Khác biệt theo demographic

Các kiểm định sử dụng một dòng cho mỗi khách hàng và chỉ giữ nhóm có ít nhất 10
khách hàng.

### Age

- Bộ nhóm tuổi chính: F = **2,75**, p = **0,0273**.
- Cách chia tuổi thay thế: F = **2,04**, p = **0,0868**.

Kết quả thay đổi khi thay đổi ranh giới nhóm tuổi. Vì vậy, age signal có độ nhạy
với cách binning và chỉ nên được xem là mô tả.

### Province/city

- F = **2,28**.
- p = **0,000196**.
- Có 29 nhóm tỉnh thành đạt điều kiện tối thiểu 10 khách hàng.

Có khác biệt trung bình giữa các tỉnh thành trong dữ liệu, nhưng dữ liệu synthetic
không cho phép suy rộng thành khác biệt địa lý ngoài thực tế.

### Occupation

Chỉ một nhóm nghề nghiệp đạt tối thiểu 10 khách hàng trong balanced panel, nên
không thực hiện kiểm định giữa các nhóm nghề nghiệp.

## 8. Kết luận Task 2

Task 2 cho thấy ba điểm chính:

1. Financial health cần được hiểu như trạng thái thay đổi theo thời gian, không
   phải nhãn khách hàng cố định.
2. Stressed-state months có discretionary share cao hơn rõ rệt, nhưng kết quả
   chỉ thể hiện association.
3. Persistence phân biệt 14 trường hợp lặp lại với 50 trường hợp tạm thời, tạo
   cơ sở phù hợp hơn cho thiết kế hỗ trợ.

Thông điệp chuyển sang Task 3:

> High engagement can coexist with financial stress. Engagement therefore
> requires financial-health context and persistence before it can inform a
> supportive customer journey.

## 9. Giới hạn sử dụng

- Dữ liệu là synthetic.
- Score formulas không được công bố.
- Panel có tháng bị thiếu.
- Không có causal design.
- `financial_health_score`, engagement hoặc support tiers không được sử dụng để
  approve, deny, price, limit hoặc restrict credit hay account access.
