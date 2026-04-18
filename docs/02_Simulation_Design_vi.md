# 02 – Thiết Kế Mô Phỏng (Simulation Design)

## Mô hình hàng đợi

Hệ thống được mô hình hóa theo **M/G/c**:

- **M** – Arrivals theo phân phối Poisson (exponential inter-arrival)
- **G** – Service time theo phân phối Gaussian có cắt dưới (min 30s)
- **c** – Số robot phục vụ song song

## Thành phần mô phỏng

```
TaskArrival
    │
    ▼
Robot Queue (c servers)
    │
    ├─── service_time ~ N(μ, σ) clipped at 30s
    │
    ├─── intervention? (Bernoulli p_int)
    │        └─── operator_wait + intervention_dur added
    │
    └─── charging? (every k tasks)
             └─── charge_duration added to robot busy_until
```

## Hồ sơ đến theo giờ (Arrival Profile)

| Giờ ca (1–8) | Trọng số tương đối |
|---|---|
| 1 | 0.6 (đầu ca thấp) |
| 2 | 0.8 |
| 3 | 1.2 |
| 4 | 1.5 (giờ cao điểm sáng) |
| 5 | 1.5 (giờ cao điểm chiều) |
| 6 | 1.2 |
| 7 | 0.8 |
| 8 | 0.5 (cuối ca thấp) |

## Thông số SLA

- **Ngưỡng on-time**: chờ ≤ 300 giây (5 phút)
- **Mục tiêu SLA**: ≥ 95% tác vụ on-time

## Chi phí mỗi ngày

| Khoản | Giá trị |
|---|---|
| Chi phí vận hành robot | $80/ngày |
| Chi phí operator | $320/ngày |
| Khấu hao robot ($45k, 5 năm) | ~$25/ngày/robot |
| Chi phí thủ công tương đương | $480/ngày |

## Số ngày mô phỏng

- 30 ngày/kịch bản (đủ để ổn định thống kê)
- Seed ngẫu nhiên cố định theo ngày để tái tạo kết quả
