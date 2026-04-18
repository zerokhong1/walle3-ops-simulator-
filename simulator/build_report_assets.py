"""
Build PNG charts and hourly_profile.csv from simulation outputs.
Usage:
    python simulator/build_report_assets.py --base-dir .
"""

import argparse
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))


def read_csv(path: str) -> list[dict]:
    with open(path) as f:
        return list(csv.DictReader(f))


def save_bar(path: str, labels, values, title: str, ylabel: str, colors=None) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(7, 4))
    x = range(len(labels))
    bars = ax.bar(x, values, color=colors or ["#4C72B0", "#DD8452", "#55A868"], width=0.5)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=11)
    ax.set_ylabel(ylabel, fontsize=10)
    ax.set_title(title, fontsize=12, fontweight="bold")
    for bar, v in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                f"{v:.1f}", ha="center", va="bottom", fontsize=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig.savefig(path, dpi=120)
    plt.close(fig)
    print(f"  chart → {path}")


def build_charts(base: str) -> None:
    summary = read_csv(os.path.join(base, "outputs", "scenario_summary.csv"))
    labels = [r["scenario"].capitalize() for r in summary]
    out = lambda name: os.path.join(base, "outputs", name)

    save_bar(out("chart_ontime_success_by_scenario.png"), labels,
             [float(r["avg_sla_pct"]) for r in summary],
             "On-Time Success Rate by Scenario", "SLA % (wait ≤ 5 min)")

    save_bar(out("chart_avg_wait_by_scenario.png"), labels,
             [float(r["avg_wait_s"]) for r in summary],
             "Avg Wait Time by Scenario", "Wait (seconds)",
             colors=["#DD8452", "#4C72B0", "#55A868"])

    save_bar(out("chart_cost_per_ontime_success.png"), labels,
             [float(r["avg_cost_per_success"]) for r in summary],
             "Cost per On-Time Success", "USD / task")

    save_bar(out("chart_payback_months.png"), labels,
             [min(float(r["payback_months"]), 60) for r in summary],
             "Payback Period", "Months",
             colors=["#DD8452", "#55A868", "#4C72B0"])

    save_bar(out("chart_peak_queue_by_scenario.png"), labels,
             [float(r["avg_peak_queue"]) for r in summary],
             "Avg Peak 15-min Queue by Scenario", "Tasks in window")

    # hourly on-time: hardened vs scaled
    daily = read_csv(os.path.join(base, "data", "daily_kpis.csv"))
    build_hourly_chart(base, daily)


def build_hourly_chart(base: str, daily: list[dict]) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from sim_core import SCENARIO_DEFAULTS, run_scenario, ARRIVAL_PROFILE
    import random

    hourly_rows = []
    for scenario in ("hardened", "scaled"):
        cfg = SCENARIO_DEFAULTS[scenario]
        records = run_scenario(scenario, n_days=5)
        by_hour: dict[int, list] = {}
        for r in records:
            h = min(int(r.arrival_s / 3600), 7)
            by_hour.setdefault(h, []).append(r)
        for h in range(8):
            recs = by_hour.get(h, [])
            sla = 100 * sum(1 for r in recs if r.on_time) / max(len(recs), 1)
            hourly_rows.append({"scenario": scenario, "hour": h, "sla_pct": round(sla, 1)})

    out_csv = os.path.join(base, "outputs", "hourly_profile.csv")
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["scenario", "hour", "sla_pct"])
        w.writeheader()
        w.writerows(hourly_rows)
    print(f"  wrote {len(hourly_rows)} rows → {out_csv}")

    fig, ax = plt.subplots(figsize=(8, 4))
    colors = {"hardened": "#4C72B0", "scaled": "#55A868"}
    for scenario in ("hardened", "scaled"):
        rows = [r for r in hourly_rows if r["scenario"] == scenario]
        hours = [int(r["hour"]) + 1 for r in rows]
        slas = [float(r["sla_pct"]) for r in rows]
        ax.plot(hours, slas, marker="o", label=scenario.capitalize(), color=colors[scenario], linewidth=2)

    ax.axhline(95, color="red", linestyle="--", linewidth=1, label="95% SLA target")
    ax.set_xlabel("Shift hour", fontsize=10)
    ax.set_ylabel("On-time rate (%)", fontsize=10)
    ax.set_title("Hourly SLA: Hardened vs Scaled", fontsize=12, fontweight="bold")
    ax.legend()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    path = os.path.join(base, "outputs", "chart_hourly_ontime_hardened_vs_scaled.png")
    fig.savefig(path, dpi=120)
    import matplotlib.pyplot as plt2
    plt2.close(fig)
    print(f"  chart → {path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-dir", default=".")
    args = parser.parse_args()
    build_charts(args.base_dir)
    print("\nDone. Run build_workbook.py next.")


if __name__ == "__main__":
    main()
