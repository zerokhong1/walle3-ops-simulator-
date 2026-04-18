# walle3-ops-simulator

Workflow bottleneck, staffing, SLA, and ROI simulation package for **WallE3-VLM**.

This repository turns `walle3-vlm` from a strong robotics demo into a **deployment-operations analysis project**. It answers the question that business/deployment stakeholders actually care about:

> In a bounded staging zone, when should you stay manual, when is **1 robot** enough, and when do you need **2 robots**?

## Why this exists

[`walle3-vlm`](https://github.com/zerokhong1/walle3-vlm) already demonstrates:
- ROS 2 Jazzy + Gazebo Harmonic
- local Qwen2.5-VL planning
- dual-loop architecture with fast safety + slower VLM inference
- LiDAR safety, camera low-obstacle handling, and anti-stuck recovery
- a natural-language "go to / find the box" indoor workflow

What is still missing for a deployment-minded portfolio is the **operations layer**:
- queueing under real request arrivals
- robot/operator staffing trade-offs
- SLA attainment and peak-hour bottlenecks
- recharge and intervention overhead
- cost per successful task
- payback comparison versus a manual reference workflow

## Phase-1 deployment hypothesis

**Bounded warehouse / staging-zone support robot**

The task unit in this simulator is intentionally aligned to the repo's real capability:
- receive a natural-language request,
- identify or search for the target inside a bounded indoor cell,
- move toward it safely,
- request human help only when needed.

This package does **not** pretend the robot is already doing manipulation, pallet transport, or open-world warehouse autonomy.

## Included artifacts

```
docs/
├── 01_Project_Framing_vi.md
├── 02_Simulation_Design_vi.md
├── 03_Scenario_Definitions_vi.md
├── 04_KPI_Dictionary_vi.md
├── 05_Experiment_Plan_vi.md
├── 06_Synthetic_Findings_vi.md
├── 07_Integration_and_Use_vi.md
├── 08_CV_Interview_Usage_vi.md
└── 09_Sources_and_Notes.md

data/
├── scenario_inputs.csv
├── arrival_profile.csv
├── task_log.csv
└── daily_kpis.csv

db/
└── walle3_ops_simulator.sqlite

sql/
├── 01_create_tables.sql
└── 02_analysis_queries.sql

outputs/
├── scenario_summary.csv
├── hourly_profile.csv
├── chart_ontime_success_by_scenario.png
├── chart_avg_wait_by_scenario.png
├── chart_cost_per_ontime_success.png
├── chart_payback_months.png
├── chart_peak_queue_by_scenario.png
└── chart_hourly_ontime_hardened_vs_scaled.png

model/
└── WALLE3_Ops_Simulator_Workbook.xlsx

simulator/
├── sim_core.py
├── run_ops_simulation.py
├── build_report_assets.py
└── build_workbook.py
```

## Fastest way to demo this project

1. Open `docs/06_Synthetic_Findings_vi.md`
2. Show `outputs/chart_ontime_success_by_scenario.png`
3. Show `outputs/chart_payback_months.png`
4. Open `model/WALLE3_Ops_Simulator_Workbook.xlsx`
5. Explain the key takeaway:
   - **Hardened (1 robot + 1 operator)** is the best near-term pilot,
   - **Scaled (2 robots + 1 operator)** is the best SLA / scale-up option,
   - **Current (1 robot + 1 operator)** is still mainly a prototype baseline.

## Best interview line

> I did not stop at building a VLM robot demo. I added a workflow simulator that models task arrivals, queueing, operator interventions, charging, SLA attainment, and payback so the prototype can be discussed like a real deployment system.

## Rebuild from scratch

```bash
pip install matplotlib openpyxl
python simulator/run_ops_simulation.py --base-dir .
python simulator/build_report_assets.py --base-dir .
python simulator/build_workbook.py --base-dir .
```

## Important note

All numbers in this repo are **synthetic scenario-planning outputs** calibrated to a repo-aligned prototype narrative. They are suitable for portfolio, case interview, and deployment discussion — not for claiming production performance.

## Related

- **WallE3-VLM** (the robot stack this simulator analyzes): https://github.com/zerokhong1/walle3-vlm
