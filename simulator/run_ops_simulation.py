"""
Run the WallE3 Ops Simulation for all scenarios and write CSV + SQLite outputs.
Usage:
    python simulator/run_ops_simulation.py --base-dir .
"""

import argparse
import csv
import os
import sqlite3
import sys
from dataclasses import asdict

sys.path.insert(0, os.path.dirname(__file__))
from sim_core import (
    SCENARIO_DEFAULTS,
    run_scenario,
    compute_daily_kpis,
    compute_scenario_summary,
)


def write_csv(path: str, rows: list[dict]) -> None:
    if not rows:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    print(f"  wrote {len(rows)} rows → {path}")


def build_sqlite(db_path: str, task_log: list[dict], daily_kpis: list[dict], summaries: list[dict]) -> None:
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    if os.path.exists(db_path):
        os.remove(db_path)
    con = sqlite3.connect(db_path)
    cur = con.cursor()

    cur.executescript(open(os.path.join(os.path.dirname(__file__), "..", "sql", "01_create_tables.sql")).read())

    for r in task_log:
        cur.execute(
            "INSERT INTO task_log VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (r["task_id"], r["scenario"], r["day"], r["arrival_s"], r["start_s"],
             r["finish_s"], r["wait_s"], r["service_s"],
             int(r["intervention"]), int(r["on_time"]), int(r["success"]))
        )

    for r in daily_kpis:
        cur.execute(
            "INSERT INTO daily_kpis VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (r["scenario"], r["day"], r["n_tasks"], r["n_ontime"], r["n_success"],
             r["n_interventions"], r["sla_pct"], r["avg_wait_s"], r["max_wait_s"],
             r["peak_queue"], r["daily_cost"], r["cost_per_success"], r["manual_cost_per_task"])
        )

    for r in summaries:
        cur.execute(
            "INSERT INTO scenario_summary VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (r["scenario"], r["n_robots"], r["n_operators"], r["avg_daily_tasks"],
             r["avg_daily_success"], r["avg_sla_pct"], r["avg_wait_s"],
             r["avg_cost_per_success"], r["avg_peak_queue"],
             r["payback_months"], r["daily_saving_usd"])
        )

    con.commit()
    con.close()
    print(f"  wrote SQLite → {db_path}")


def build_arrival_profile(base_dir: str) -> None:
    rows = []
    for scenario in SCENARIO_DEFAULTS:
        cfg = SCENARIO_DEFAULTS[scenario]
        base_lam = cfg["daily_arrivals"] / 8
        from sim_core import ARRIVAL_PROFILE
        for h, w in ARRIVAL_PROFILE.items():
            rows.append({"scenario": scenario, "hour": h, "arrivals_per_hour": round(base_lam * w, 1)})
    write_csv(os.path.join(base_dir, "data", "arrival_profile.csv"), rows)


def build_scenario_inputs(base_dir: str) -> None:
    rows = []
    for name, cfg in SCENARIO_DEFAULTS.items():
        rows.append({"scenario": name, **cfg})
    write_csv(os.path.join(base_dir, "data", "scenario_inputs.csv"), rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-dir", default=".")
    parser.add_argument("--days", type=int, default=30)
    args = parser.parse_args()

    base = args.base_dir
    n_days = args.days

    all_task_rows = []
    all_daily_kpis = []
    all_summaries = []

    for scenario in SCENARIO_DEFAULTS:
        print(f"\n[{scenario}] simulating {n_days} days…")
        cfg = SCENARIO_DEFAULTS[scenario]
        records = run_scenario(scenario, n_days=n_days)
        task_rows = [asdict(r) for r in records]
        daily = compute_daily_kpis(records, scenario, cfg)
        summary = compute_scenario_summary(scenario, daily, cfg)

        all_task_rows.extend(task_rows)
        all_daily_kpis.extend(daily)
        all_summaries.append(summary)

        print(f"  tasks={len(task_rows)}  avg_sla={summary['avg_sla_pct']}%  payback={summary['payback_months']}mo")

    write_csv(os.path.join(base, "data", "task_log.csv"), all_task_rows)
    write_csv(os.path.join(base, "data", "daily_kpis.csv"), all_daily_kpis)
    write_csv(os.path.join(base, "outputs", "scenario_summary.csv"), all_summaries)

    build_arrival_profile(base)
    build_scenario_inputs(base)
    build_sqlite(os.path.join(base, "db", "walle3_ops_simulator.sqlite"), all_task_rows, all_daily_kpis, all_summaries)

    print("\nDone. Run build_report_assets.py next.")


if __name__ == "__main__":
    main()
