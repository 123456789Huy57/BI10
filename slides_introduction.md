# Introduction Slides — BI10 Round 01

## Slide 3 — Business context

### Insight-led title

**ITB needs to understand customer wellbeing and engagement — not make credit decisions**

### Slide content

**Business question**

How can ITB better understand differences in customers' financial wellbeing,
engagement, and spending behaviour so that customer journeys become more relevant?

**What this case is about**

- Understanding customer states
- Identifying meaningful spending and engagement patterns
- Designing targeted, supportive customer journeys

**What this case is not about**

- Credit-risk scoring
- Credit approval or rejection
- Reducing credit limits
- Locking customer accounts

### Non-negotiable guardrail

> `financial_health_score` is a financial-wellbeing indicator for customer
> understanding only. It must never be used to deny credit, reduce a credit
> limit, or lock an account.

### Speaker note — tiếng Việt, giải thích đơn giản

ITB không yêu cầu nhóm dự đoán ai có khả năng vỡ nợ để từ chối họ. Bài toán là
hiểu khách hàng đang có tình hình tài chính và mức độ tương tác như thế nào, từ đó
thiết kế cách hỗ trợ phù hợp hơn.

Điểm `financial_health_score` chỉ được dùng như một thước đo mô tả wellbeing trong
phân tích này. Nó không phải credit score và không được dùng cho quyết định tín dụng.

### Speaker takeaway

**We are studying customer understanding and supportive journeys, not making
credit decisions.**

### Design direction

- Use a simple split layout: “What ITB wants to understand” versus “What ITB
  must not use this analysis for”.
- Put the guardrail in a visible footer or highlighted box.
- Avoid showing a segment chart on this slide; segmentation comes later.

---

## Slide 4 — Dataset and approach

### Insight-led title

**Two complementary datasets connect monthly customer conditions with actual spending behaviour**

### Slide content

#### 1. Customer-month dataset

- **10,992 customer-month records**
- **999 unique customers**
- **January–December 2025**
- One row means: **one customer observed in one month**
- Contains monthly health, engagement, income, balance, spending-ratio, and
  activity measures

#### 2. Transaction dataset

- **1,852,394 transactions**
- **999 unique customers**
- **January–December 2025**
- One row means: **one individual transaction**
- Contains transaction time, amount, category, province, channel, and payment
  behaviour

#### How the datasets connect

`consumer_id` is the common customer key.

#### Analytical approach

1. Audit data structure, coverage, and join quality.
2. Describe the overall spending landscape.
3. Compare customer groups at customer-level grain.
4. Test financial-health and engagement patterns without assuming causality.
5. Build segments using fixed definitions and validate them with data-driven
   clustering.
6. Link each recommendation to an observed finding and label assumptions clearly.

### Method guardrails

- Each customer counts once in customer-level comparisons.
- CONFIG thresholds are fixed before interpreting results.
- Score-adjacent variables are not automatically treated as independent drivers.
- Correlation is not causation.
- Observed metrics and `[ASSUMPTION]` business targets remain separate.

### Speaker note — tiếng Việt, giải thích đơn giản

Chúng ta có hai góc nhìn bổ sung cho nhau:

- Bảng customer-month cho biết mỗi khách hàng trong từng tháng đang có tình hình
  tài chính và mức độ tương tác như thế nào.
- Bảng transaction cho biết từng giao dịch thực tế xảy ra ra sao: số tiền, thời
  gian, category và kênh giao dịch.

Hai bảng nối với nhau bằng mã khách hàng `consumer_id`.

Điểm cần nhớ nhất là: khi phân tích từng giao dịch, ta có thể dùng từng dòng giao
dịch. Nhưng khi so sánh nhóm khách hàng, mỗi khách hàng chỉ được tính một lần.
Nếu lấy 12 tháng của cùng một người coi như 12 người khác nhau, kết quả kiểm định
có thể trông rất “chắc chắn” nhưng thực ra bị phóng đại.

### Coverage note

The customer-month table contains `10,992 / (999 × 12) = 91.7%` of the theoretical
customer-month observations. Missing months are therefore recorded and considered
when evaluating time-based findings.

### Speaker takeaway

**The customer-month table explains customer condition; the transaction table
explains what customers actually did. We keep these levels separate before
comparing groups.**

### Design direction

- Use two large cards for the two datasets.
- Put `consumer_id` between the cards as the join key.
- Show the six-step approach as a thin horizontal process bar.
- Keep technical cautions in a small “analysis guardrails” strip, not as dense
  statistical text.

---

## What these slides deliberately do not claim

- They do not claim that engagement causes financial stress.
- They do not claim that any observed spending pattern is an independent driver
  of either score.
- They do not claim that the customer-month panel is complete.
- They do not introduce the final central hypothesis verdict.
- They do not introduce recommendations before the evidence is shown.

## Data sources used for these slides

- `consumer_financial_health_engagement_2025.csv`
- `consumer_transactions_2025.parquet.gz`
- `data_dictionary.xlsx`
