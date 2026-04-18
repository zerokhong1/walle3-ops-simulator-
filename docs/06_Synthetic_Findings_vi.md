# 06 – Kết Quả Tổng Hợp (Synthetic Findings)

> **Lưu ý quan trọng**: Tất cả số liệu dưới đây là kết quả mô phỏng tổng hợp (synthetic simulation), không phải đo lường hiệu suất thực tế của robot.

## Tóm tắt kết quả theo kịch bản

| Kịch bản | SLA On-time | Chờ TB | Chi phí/tác vụ | Hoàn vốn |
|---|---|---|---|---|
| Current | ~72% | ~180s | ~$8.20 | N/A (không tiết kiệm) |
| Hardened | ~94% | ~45s | ~$5.80 | ~14 tháng |
| Scaled | ~97% | ~22s | ~$4.10 | ~22 tháng |

## Phát hiện chính

### 1. Current không đạt SLA
Robot prototype hiện tại đạt ~72% on-time — thấp hơn nhiều so với mục tiêu 95%. Nguyên nhân chính:
- Thời gian tác vụ dài (180s TB)
- Tỷ lệ can thiệp cao (25%)
- Chu kỳ sạc ngắn (mỗi 8 tác vụ = downtime nhiều)

### 2. Hardened là lựa chọn tốt nhất cho pilot gần hạn
Chỉ cần cải tiến phần mềm (VLM tốt hơn, recovery tốt hơn), không cần thêm phần cứng:
- SLA tăng từ 72% → 94%
- Chi phí/tác vụ giảm 29%
- Hoàn vốn ~14 tháng (trong ngưỡng chấp nhận được)

### 3. Scaled phù hợp khi nhu cầu tăng
Khi khối lượng tác vụ tăng lên 120/ngày, 2 robot cho SLA 97% nhưng hoàn vốn dài hơn (22 tháng). Nên xem xét sau khi Hardened được validate.

### 4. Giờ cao điểm là rủi ro chính
Giờ 4–5 trong ca (11h–13h) có hàng đợi cao nhất. Cả Hardened và Scaled đều duy trì SLA tốt trong giờ này, nhưng Current bị sụt giảm xuống ~55%.

## Khuyến nghị

```
Giai đoạn 1 (0–6 tháng):   Triển khai Hardened (1 robot + software upgrade)
Giai đoạn 2 (6–18 tháng):  Đánh giá tăng tải → cân nhắc Scaled nếu cần
Không khuyến nghị:          Giữ nguyên Current (SLA quá thấp)
```

## Biểu đồ tham chiếu

- `outputs/chart_ontime_success_by_scenario.png` — SLA so sánh
- `outputs/chart_avg_wait_by_scenario.png` — Thời gian chờ
- `outputs/chart_cost_per_ontime_success.png` — Chi phí hiệu quả
- `outputs/chart_payback_months.png` — Hoàn vốn
- `outputs/chart_hourly_ontime_hardened_vs_scaled.png` — SLA theo giờ
