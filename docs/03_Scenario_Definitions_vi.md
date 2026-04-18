# 03 – Định Nghĩa Kịch Bản (Scenario Definitions)

## Ba kịch bản so sánh

### Kịch bản A – Current (Hiện tại)

> Baseline prototype: 1 robot, cấu hình mặc định, chưa tối ưu

| Thông số | Giá trị |
|---|---|
| Số robot | 1 |
| Số operator | 1 |
| Thời gian tác vụ TB | 180s ± 60s |
| Xác suất cần can thiệp | 25% |
| Thời gian can thiệp TB | 90s |
| Chu kỳ sạc | mỗi 8 tác vụ |
| Thời gian sạc | 900s (15 phút) |
| Tác vụ đến/ngày | 60 |

**Mục đích**: Đo lường hiệu suất prototype thực tế, xác định điểm yếu.

---

### Kịch bản B – Hardened (Tăng cường)

> 1 robot được tối ưu phần mềm: nhanh hơn, ít can thiệp hơn, sạc hiệu quả hơn

| Thông số | Giá trị |
|---|---|
| Số robot | 1 |
| Số operator | 1 |
| Thời gian tác vụ TB | 140s ± 40s |
| Xác suất cần can thiệp | 12% |
| Thời gian can thiệp TB | 75s |
| Chu kỳ sạc | mỗi 12 tác vụ |
| Thời gian sạc | 720s (12 phút) |
| Tác vụ đến/ngày | 72 |

**Mục đích**: Mô phỏng cải tiến phần mềm (VLM tốt hơn, recovery tốt hơn) — không cần thêm phần cứng.

---

### Kịch bản C – Scaled (Mở rộng)

> 2 robot + 1 operator, phần mềm hardened, tải cao hơn

| Thông số | Giá trị |
|---|---|
| Số robot | 2 |
| Số operator | 1 |
| Thời gian tác vụ TB | 140s ± 40s |
| Xác suất cần can thiệp | 12% |
| Thời gian can thiệp TB | 75s |
| Chu kỳ sạc | mỗi 12 tác vụ |
| Thời gian sạc | 720s |
| Tác vụ đến/ngày | 120 |

**Mục đích**: Đánh giá khả năng mở rộng khi nhu cầu tăng gấp đôi.

---

## Lưu ý

Tất cả số liệu là **synthetic** (tổng hợp), được hiệu chỉnh để phản ánh bối cảnh thực tế của prototype. Không phải số liệu hiệu suất sản xuất.
