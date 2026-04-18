# 04 – Từ Điển KPI (KPI Dictionary)

## KPI cấp tác vụ (Task-level)

| KPI | Định nghĩa | Đơn vị |
|---|---|---|
| `wait_s` | Thời gian chờ = start_s − arrival_s | giây |
| `service_s` | Tổng thời gian phục vụ (bao gồm can thiệp nếu có) | giây |
| `on_time` | wait_s ≤ 300s | boolean |
| `success` | on_time AND service_s < 3× task_mean | boolean |
| `intervention` | Có yêu cầu operator can thiệp | boolean |

## KPI cấp ngày (Daily)

| KPI | Định nghĩa | Đơn vị |
|---|---|---|
| `n_tasks` | Số tác vụ đến trong ngày | tác vụ |
| `n_ontime` | Số tác vụ hoàn thành đúng hạn | tác vụ |
| `n_success` | Số tác vụ thành công hoàn toàn | tác vụ |
| `sla_pct` | n_ontime / n_tasks × 100 | % |
| `avg_wait_s` | Thời gian chờ trung bình | giây |
| `max_wait_s` | Thời gian chờ tối đa (worst case) | giây |
| `peak_queue` | Số tác vụ đến trong cửa sổ 15 phút cao nhất | tác vụ |
| `daily_cost` | Operator + robot_ops + khấu hao | USD |
| `cost_per_success` | daily_cost / n_success | USD/tác vụ |

## KPI cấp kịch bản (Scenario-level)

| KPI | Định nghĩa | Đơn vị |
|---|---|---|
| `avg_sla_pct` | Trung bình SLA 30 ngày | % |
| `avg_wait_s` | Trung bình thời gian chờ | giây |
| `avg_cost_per_success` | Trung bình chi phí/tác vụ thành công | USD |
| `avg_peak_queue` | Trung bình hàng đợi cao điểm | tác vụ |
| `payback_months` | Hoàn vốn = capex robot / tiết kiệm hàng tháng | tháng |
| `daily_saving_usd` | Chi phí thủ công − chi phí robot/ngày | USD |

## Định nghĩa SLA

```
SLA on-time = P(wait ≤ 5 phút)
Mục tiêu: ≥ 95%
```

Ngưỡng 5 phút được chọn dựa trên kỳ vọng thực tế trong môi trường kho staging nội bộ — không phải SLA khách hàng cuối.
