# 07 – Tích Hợp và Sử Dụng (Integration & Use)

## Cài đặt

```bash
# Clone repo
git clone https://github.com/zerokhong1/walle3-ops-simulator.git
cd walle3-ops-simulator

# Cài dependencies
pip install matplotlib openpyxl
```

## Tái tạo toàn bộ kết quả

```bash
# Bước 1: Chạy mô phỏng (sinh data CSV + SQLite)
python simulator/run_ops_simulation.py --base-dir .

# Bước 2: Tạo biểu đồ PNG
python simulator/build_report_assets.py --base-dir .

# Bước 3: Tạo Excel workbook
python simulator/build_workbook.py --base-dir .
```

## Tùy chỉnh kịch bản

Chỉnh sửa `simulator/sim_core.py`, mục `SCENARIO_DEFAULTS`:

```python
SCENARIO_DEFAULTS = {
    "my_scenario": {
        "n_robots": 1,
        "n_operators": 1,
        "task_mean_s": 120,      # thời gian tác vụ TB (giây)
        "task_std_s": 30,        # độ lệch chuẩn
        "intervention_prob": 0.10, # xác suất cần operator
        "intervention_mean_s": 60, # thời gian can thiệp TB
        "charge_cycle_tasks": 15,  # sạc sau N tác vụ
        "charge_duration_s": 600,  # thời gian sạc
        "daily_arrivals": 80,      # tác vụ/ngày
        "operator_cost_day": 320,
        "robot_cost_day": 80,
        "manual_cost_day": 480,
        "manual_throughput_day": 50,
    }
}
```

## Truy vấn SQLite

```bash
sqlite3 db/walle3_ops_simulator.sqlite < sql/02_analysis_queries.sql
```

## Tích hợp với walle3-vlm

Simulator này được thiết kế độc lập — không cần ROS 2 để chạy. Nó mô hình hóa hành vi thực tế của `walle3-vlm` dựa trên:
- Thời gian thực hiện tác vụ đo được từ Gazebo simulation
- Tỷ lệ anti-stuck recovery từ log thực nghiệm
- Chu kỳ sạc từ thông số pin robot thực tế

Để cập nhật tham số từ dữ liệu thực, đo các giá trị sau từ ROS 2 log và cập nhật `SCENARIO_DEFAULTS`.
