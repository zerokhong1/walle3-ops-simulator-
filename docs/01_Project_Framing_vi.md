# 01 – Khung Dự Án (Project Framing)

## Bối cảnh

`walle3-vlm` là một robot demo ROS 2 + VLM hoạt động trong không gian có giới hạn (bounded indoor zone). Robot nhận lệnh ngôn ngữ tự nhiên, tìm kiếm mục tiêu, di chuyển an toàn và yêu cầu hỗ trợ người khi cần.

Gói `walle3-ops-simulator` bổ sung **lớp vận hành** (operations layer) để trả lời câu hỏi thực tế của người triển khai:

> Trong một khu staging có giới hạn, khi nào nên dùng thủ công, khi nào 1 robot là đủ, khi nào cần 2 robot?

## Phạm vi (Scope)

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Mô phỏng hàng đợi tác vụ (M/G/c) | Thao tác vật lý (manipulation) |
| SLA chờ ≤ 5 phút | Vận chuyển pallet |
| Chi phí vận hành và hoàn vốn | Tự động hóa kho mở |
| So sánh thủ công vs robot | Thị giác máy thực tế |

## Giả thuyết triển khai (Phase-1)

- **Đơn vị tác vụ**: nhận yêu cầu → tìm mục tiêu → di chuyển → gọi người khi kẹt
- **Không gian**: khu staging/kho có giới hạn (~500 m²)
- **Ca làm việc**: 8 giờ/ngày, 5 ngày/tuần
- **Mức đến**: 60–120 tác vụ/ngày tùy kịch bản

## Câu hỏi nghiên cứu

1. SLA 95% on-time (chờ ≤ 5 phút) có đạt được không với 1 robot?
2. Chi phí mỗi tác vụ thành công so với thủ công là bao nhiêu?
3. Thời gian hoàn vốn robot là bao lâu?
4. Khi nào cần nâng cấp lên 2 robot?
