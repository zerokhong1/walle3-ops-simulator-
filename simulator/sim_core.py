"""
Core simulation engine for WallE3 Ops Simulator.
Models task arrivals, queueing, robot states, operator interventions,
charging cycles, SLA attainment, and cost accounting.
"""

import random
import math
from dataclasses import dataclass, field
from typing import List, Optional


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

SECONDS_PER_DAY = 8 * 3600  # 8-hour operational shift

ARRIVAL_PROFILE = {  # relative weight per hour (0-7 within shift)
    0: 0.6, 1: 0.8, 2: 1.2, 3: 1.5,
    4: 1.5, 5: 1.2, 6: 0.8, 7: 0.5,
}

SLA_THRESHOLD_S = 300  # 5-minute on-time threshold

SCENARIO_DEFAULTS = {
    "current": {
        "n_robots": 1,
        "n_operators": 1,
        "task_mean_s": 180,
        "task_std_s": 60,
        "intervention_prob": 0.25,
        "intervention_mean_s": 90,
        "charge_cycle_tasks": 8,
        "charge_duration_s": 900,
        "daily_arrivals": 60,
        "operator_cost_day": 320,
        "robot_cost_day": 80,
        "manual_cost_day": 480,
        "manual_throughput_day": 50,
    },
    "hardened": {
        "n_robots": 1,
        "n_operators": 1,
        "task_mean_s": 140,
        "task_std_s": 40,
        "intervention_prob": 0.12,
        "intervention_mean_s": 75,
        "charge_cycle_tasks": 12,
        "charge_duration_s": 720,
        "daily_arrivals": 72,
        "operator_cost_day": 320,
        "robot_cost_day": 80,
        "manual_cost_day": 480,
        "manual_throughput_day": 50,
    },
    "scaled": {
        "n_robots": 2,
        "n_operators": 1,
        "task_mean_s": 140,
        "task_std_s": 40,
        "intervention_prob": 0.12,
        "intervention_mean_s": 75,
        "charge_cycle_tasks": 12,
        "charge_duration_s": 720,
        "daily_arrivals": 120,
        "operator_cost_day": 320,
        "robot_cost_day": 80,
        "manual_cost_day": 480,
        "manual_throughput_day": 50,
    },
}


# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class TaskRecord:
    task_id: int
    scenario: str
    day: int
    arrival_s: float
    start_s: float
    finish_s: float
    wait_s: float
    service_s: float
    intervention: bool
    on_time: bool
    success: bool


@dataclass
class RobotState:
    robot_id: int
    busy_until: float = 0.0
    tasks_since_charge: int = 0
    charging_until: float = 0.0

    def available_at(self, charge_cycle: int, charge_dur: float) -> float:
        if self.tasks_since_charge >= charge_cycle:
            return max(self.busy_until, self.charging_until)
        return self.busy_until


# ---------------------------------------------------------------------------
# Simulation
# ---------------------------------------------------------------------------

def _sample_interarrival(lam: float) -> float:
    return random.expovariate(lam)


def _sample_service(mean: float, std: float) -> float:
    s = random.gauss(mean, std)
    return max(30.0, s)


def run_day(scenario: str, day: int, cfg: dict, rng_seed: int) -> List[TaskRecord]:
    random.seed(rng_seed)

    n_robots = cfg["n_robots"]
    n_op = cfg["n_operators"]
    lam = cfg["daily_arrivals"] / SECONDS_PER_DAY  # arrivals per second

    robots = [RobotState(i) for i in range(n_robots)]
    operator_busy_until = [0.0] * n_op

    records: List[TaskRecord] = []
    t = 0.0
    task_id = day * 10000

    while t < SECONDS_PER_DAY:
        dt = _sample_interarrival(lam)
        # scale by hourly weight
        hour = min(int(t / 3600), 7)
        weight = ARRIVAL_PROFILE.get(hour, 1.0)
        effective_dt = dt / weight
        t += effective_dt
        if t >= SECONDS_PER_DAY:
            break

        arrival = t
        task_id += 1

        # pick earliest-available robot
        robot = min(robots, key=lambda r: r.available_at(cfg["charge_cycle_tasks"], cfg["charge_duration_s"]))
        robot_avail = robot.available_at(cfg["charge_cycle_tasks"], cfg["charge_duration_s"])

        # operator needed for intervention?
        needs_intervention = random.random() < cfg["intervention_prob"]
        op_idx = min(range(n_op), key=lambda i: operator_busy_until[i])
        op_avail = operator_busy_until[op_idx]

        start = max(arrival, robot_avail)
        service = _sample_service(cfg["task_mean_s"], cfg["task_std_s"])

        if needs_intervention:
            intervention_start = start + service * 0.6
            intervention_dur = random.gauss(cfg["intervention_mean_s"], cfg["intervention_mean_s"] * 0.3)
            intervention_dur = max(20.0, intervention_dur)
            actual_op_start = max(intervention_start, op_avail)
            delay = max(0.0, actual_op_start - intervention_start)
            service += delay + intervention_dur
            operator_busy_until[op_idx] = actual_op_start + intervention_dur

        finish = start + service

        # charging check
        robot.tasks_since_charge += 1
        if robot.tasks_since_charge >= cfg["charge_cycle_tasks"]:
            robot.charging_until = finish + cfg["charge_duration_s"]
            robot.tasks_since_charge = 0

        robot.busy_until = finish

        wait = start - arrival
        on_time = wait <= SLA_THRESHOLD_S
        success = on_time and (service < cfg["task_mean_s"] * 3)

        records.append(TaskRecord(
            task_id=task_id,
            scenario=scenario,
            day=day,
            arrival_s=round(arrival, 1),
            start_s=round(start, 1),
            finish_s=round(finish, 1),
            wait_s=round(wait, 1),
            service_s=round(service, 1),
            intervention=needs_intervention,
            on_time=on_time,
            success=success,
        ))

    return records


def run_scenario(scenario: str, n_days: int = 30, cfg_overrides: Optional[dict] = None) -> List[TaskRecord]:
    cfg = {**SCENARIO_DEFAULTS[scenario]}
    if cfg_overrides:
        cfg.update(cfg_overrides)

    all_records = []
    for day in range(n_days):
        records = run_day(scenario, day, cfg, rng_seed=42 + day + hash(scenario) % 1000)
        all_records.extend(records)
    return all_records


# ---------------------------------------------------------------------------
# KPI aggregation
# ---------------------------------------------------------------------------

def compute_daily_kpis(records: List[TaskRecord], scenario: str, cfg: dict) -> List[dict]:
    from collections import defaultdict
    by_day: dict = defaultdict(list)
    for r in records:
        by_day[r.day].append(r)

    daily = []
    robot_capex_amort = 45_000 / 365  # $45k robot, 5yr → per day
    robot_capex_amort /= 1  # rough

    for day, recs in sorted(by_day.items()):
        n = len(recs)
        n_ontime = sum(1 for r in recs if r.on_time)
        n_success = sum(1 for r in recs if r.success)
        n_interventions = sum(1 for r in recs if r.intervention)
        avg_wait = sum(r.wait_s for r in recs) / n if n else 0
        max_wait = max((r.wait_s for r in recs), default=0)

        daily_cost = cfg["operator_cost_day"] + cfg["n_robots"] * cfg["robot_cost_day"] + robot_capex_amort * cfg["n_robots"]
        cost_per_success = daily_cost / max(n_success, 1)

        manual_cost = cfg["manual_cost_day"]
        manual_tasks = cfg["manual_throughput_day"]
        manual_cpt = manual_cost / manual_tasks

        # peak queue: max tasks arriving in any 15-min window
        windows = {}
        for r in recs:
            w = int(r.arrival_s / 900)
            windows[w] = windows.get(w, 0) + 1
        peak_queue = max(windows.values(), default=0)

        daily.append({
            "scenario": scenario,
            "day": day,
            "n_tasks": n,
            "n_ontime": n_ontime,
            "n_success": n_success,
            "n_interventions": n_interventions,
            "sla_pct": round(100 * n_ontime / max(n, 1), 1),
            "avg_wait_s": round(avg_wait, 1),
            "max_wait_s": round(max_wait, 1),
            "peak_queue": peak_queue,
            "daily_cost": round(daily_cost, 2),
            "cost_per_success": round(cost_per_success, 2),
            "manual_cost_per_task": round(manual_cpt, 2),
        })
    return daily


def compute_scenario_summary(scenario: str, daily_kpis: List[dict], cfg: dict) -> dict:
    n_days = len(daily_kpis)
    avg_sla = sum(d["sla_pct"] for d in daily_kpis) / n_days
    avg_wait = sum(d["avg_wait_s"] for d in daily_kpis) / n_days
    avg_cps = sum(d["cost_per_success"] for d in daily_kpis) / n_days
    avg_peak = sum(d["peak_queue"] for d in daily_kpis) / n_days
    avg_tasks = sum(d["n_tasks"] for d in daily_kpis) / n_days
    avg_success = sum(d["n_success"] for d in daily_kpis) / n_days

    robot_capex = 45_000 * cfg["n_robots"]
    daily_saving = cfg["manual_cost_day"] - (cfg["operator_cost_day"] + cfg["n_robots"] * cfg["robot_cost_day"])
    payback_months = (robot_capex / max(daily_saving * 22, 1)) if daily_saving > 0 else 999.0

    return {
        "scenario": scenario,
        "n_robots": cfg["n_robots"],
        "n_operators": cfg["n_operators"],
        "avg_daily_tasks": round(avg_tasks, 1),
        "avg_daily_success": round(avg_success, 1),
        "avg_sla_pct": round(avg_sla, 1),
        "avg_wait_s": round(avg_wait, 1),
        "avg_cost_per_success": round(avg_cps, 2),
        "avg_peak_queue": round(avg_peak, 1),
        "payback_months": round(payback_months, 1),
        "daily_saving_usd": round(daily_saving, 2),
    }
