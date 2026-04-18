# 05 – Kế Hoạch Thực Nghiệm (Experiment Plan)

## Mục tiêu

Xác định kịch bản triển khai tối ưu theo ba tiêu chí:
1. SLA đạt ≥ 95% on-time
2. Chi phí mỗi tác vụ thành công thấp nhất
3. Thời gian hoàn vốn ngắn nhất

## Ma trận thực nghiệm

| Thực nghiệm | Kịch bản | Biến độc lập | KPI mục tiêu |
|---|---|---|---|
| E1 | Current vs Hardened | task_mean, intervention_prob | SLA%, avg_wait |
| E2 | Hardened vs Scaled | n_robots, daily_arrivals | SLA%, peak_queue |
| E3 | Tất cả | Tất cả | cost_per_success, payback |
| E4 | Hardened vs Scaled | giờ trong ngày | hourly SLA heatmap |

## Điều kiện kiểm soát

- Số ngày mô phỏng: 30 ngày/kịch bản
- Seed ngẫu nhiên: cố định theo ngày (42 + day + hash(scenario))
- Hồ sơ đến: giống nhau (ARRIVAL_PROFILE) — chỉ scale theo daily_arrivals
- Chi phí cố định: operator $320/ngày, robot $80/ngày

## Tiêu chí quyết định

```
IF avg_sla_pct >= 95 AND payback_months <= 18:
    → Khuyến nghị triển khai
ELIF avg_sla_pct >= 90:
    → Cần cải tiến phần mềm trước
ELSE:
    → Không đủ điều kiện triển khai
```

## Lịch trình (nếu áp dụng thực tế)

| Tuần | Hoạt động |
|---|---|
| 1 | Chạy mô phỏng baseline (Current) |
| 2 | Phân tích bottleneck, thiết kế Hardened |
| 3 | Chạy Hardened + Scaled, so sánh |
| 4 | Viết báo cáo, chuẩn bị demo |
