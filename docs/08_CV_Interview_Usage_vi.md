# 08 – Sử Dụng trong CV và Phỏng Vấn (CV & Interview Usage)

## Cách trình bày dự án này trong CV

### Mô tả ngắn (1 dòng)
> Built an operations simulator for a ROS 2 + VLM warehouse robot: modeled queueing, SLA attainment, staffing trade-offs, and ROI payback across 3 deployment scenarios.

### Mô tả đầy đủ (bullet points)
- Designed an M/G/c discrete-event simulation in Python modeling task arrivals, robot charging cycles, operator interventions, and SLA attainment for a ROS 2 + Qwen2.5-VL indoor robot
- Compared 3 deployment scenarios (prototype / hardened / 2-robot scale) across 30-day simulation windows; identified software-only upgrade path achieving 94% SLA at 14-month payback
- Generated reproducible outputs: SQLite database, CSV KPI exports, 6 Matplotlib charts, and Excel workbook with embedded visualizations

### Kỹ năng thể hiện
`Python` · `Discrete-event simulation` · `Queueing theory` · `Operations research` · `Data visualization (Matplotlib)` · `SQLite` · `Excel automation (openpyxl)` · `ROS 2` · `VLM integration`

---

## Câu hỏi phỏng vấn thường gặp và gợi ý trả lời

### "Tại sao bạn xây dựng simulator này?"
> Tôi muốn thể hiện rằng mình không chỉ xây robot demo — tôi nghĩ đến deployment. Câu hỏi quan trọng nhất với stakeholder là: với ngân sách X, khi nào nên deploy 1 robot, khi nào cần 2? Simulator cho phép trả lời câu đó trước khi tốn tiền phần cứng thật.

### "Model của bạn có giới hạn gì?"
> Tôi dùng M/G/c — arrival Poisson, service Gaussian. Thực tế có thể có batch arrival hoặc service time long-tail. Tôi cũng giả định operator luôn sẵn sàng theo FIFO, nhưng thực tế operator có thể đang làm việc khác. Đây là tradeoff có chủ ý để giữ model đơn giản và có thể giải thích được.

### "Bạn validate model thế nào?"
> Tôi calibrate tham số từ Gazebo simulation logs và thiết kế để dễ cập nhật khi có dữ liệu thực. Các con số hiện tại là synthetic — tôi nói rõ điều này trong documentation.

### "Kết quả quan trọng nhất là gì?"
> Hardened (phần mềm tốt hơn, không thêm phần cứng) đạt 94% SLA và hoàn vốn 14 tháng — tốt hơn nhiều so với hiện tại (72% SLA) mà không cần đầu tư thêm robot.

### "Bước tiếp theo của dự án này là gì?"
> Chạy robot thật trong Gazebo, đo thời gian tác vụ và tỷ lệ can thiệp thực, cập nhật tham số, sau đó re-run simulator. Đây là vòng lặp calibration — model và thực nghiệm bổ sung cho nhau.

---

## Câu hỏi kỹ thuật nâng cao

### "Tại sao chọn M/G/c thay vì discrete-event simulation framework như SimPy?"
> Tôi tự implement để hiểu rõ từng thành phần và dễ explain. SimPy tốt hơn cho production, nhưng với portfolio demo, code đơn giản và rõ ràng quan trọng hơn.

### "Bạn xử lý charging cycle thế nào?"
> Mỗi robot track số tác vụ đã làm từ lần sạc cuối. Khi đạt ngưỡng, robot vào trạng thái charging sau tác vụ hiện tại — busy_until được cộng thêm charge_duration. Robot tiếp theo trong pool sẽ được chọn thay thế.
