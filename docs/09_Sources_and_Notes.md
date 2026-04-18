# 09 – Sources and Notes

## Simulation methodology

- **Queueing model**: M/G/c (Poisson arrivals, general service times, c servers)
- **Reference**: Kleinrock, L. (1975). *Queueing Systems, Volume 1: Theory*. Wiley.
- **Arrival modulation**: non-homogeneous Poisson via hourly weight scaling
- **Service time distribution**: Gaussian clipped at lower bound (30s), parameterized per scenario

## Robot cost assumptions

| Item | Value | Source |
|---|---|---|
| Robot capital cost | $45,000 | Typical warehouse mobile robot (2024 market) |
| Robot amortization | 5 years straight-line | Standard accounting assumption |
| Operator daily cost | $320/day | ~$40/hr × 8hr shift |
| Manual workflow cost | $480/day | Includes labor + overhead markup |
| Manual throughput | 50 tasks/day | Conservative estimate for manual retrieval |

## WallE3-VLM references

- Repository: https://github.com/zerokhong1/walle3-vlm
- Stack: ROS 2 Jazzy, Gazebo Harmonic, Qwen2.5-VL (local inference)
- Architecture: dual-loop (fast safety loop + slow VLM planning loop)
- Task type: indoor bounded-zone navigation + natural language understanding

## Simulation parameters calibration

Simulation parameters were **estimated** (not measured) based on:
- Typical indoor AMR (Autonomous Mobile Robot) benchmarks
- Gazebo simulation characteristics of the WallE3-VLM robot
- Conservative assumptions to avoid overstating robot performance

**These are synthetic scenario-planning outputs, not production performance claims.**

## Tools used

| Tool | Purpose |
|---|---|
| Python 3.10+ | Core simulation engine |
| Matplotlib | Chart generation |
| openpyxl | Excel workbook generation |
| SQLite3 | Structured data storage |
| csv (stdlib) | Data I/O |

## Disclaimer

All quantitative findings in this repository are synthetic simulations calibrated to a portfolio/interview narrative. They are appropriate for:
- Portfolio demonstration
- Case interview discussion
- Deployment hypothesis exploration

They are **not** appropriate for:
- Claiming measured robot performance
- Production deployment decisions without real data
- Academic publication
