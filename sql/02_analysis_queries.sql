-- ============================================================
-- WallE3 Ops Simulator – Analysis Queries
-- ============================================================

-- 1. SLA summary by scenario
SELECT scenario,
       AVG(sla_pct)          AS avg_sla_pct,
       MIN(sla_pct)          AS min_sla_pct,
       MAX(sla_pct)          AS max_sla_pct,
       AVG(avg_wait_s)       AS avg_wait_s,
       AVG(cost_per_success) AS avg_cost_per_success
FROM daily_kpis
GROUP BY scenario
ORDER BY avg_sla_pct DESC;

-- 2. Peak-hour bottleneck: days where SLA < 90%
SELECT scenario, day, sla_pct, peak_queue, avg_wait_s
FROM daily_kpis
WHERE sla_pct < 90
ORDER BY scenario, sla_pct ASC;

-- 3. Intervention rate by scenario
SELECT scenario,
       COUNT(*) AS total_tasks,
       SUM(intervention) AS interventions,
       ROUND(100.0 * SUM(intervention) / COUNT(*), 1) AS intervention_pct
FROM task_log
GROUP BY scenario;

-- 4. Wait time percentiles (approx via sorted ranks)
SELECT scenario,
       ROUND(AVG(wait_s), 1)                         AS avg_wait_s,
       ROUND(MAX(wait_s), 1)                         AS p100_wait_s
FROM task_log
GROUP BY scenario;

-- 5. Cost comparison: robot vs manual
SELECT s.scenario,
       s.avg_cost_per_success   AS robot_cost_per_success,
       d.manual_cost_per_task   AS manual_cost_per_task,
       ROUND(d.manual_cost_per_task - s.avg_cost_per_success, 2) AS saving_per_task
FROM scenario_summary s
JOIN (
    SELECT scenario, AVG(manual_cost_per_task) AS manual_cost_per_task
    FROM daily_kpis GROUP BY scenario
) d ON s.scenario = d.scenario
ORDER BY saving_per_task DESC;

-- 6. Payback analysis
SELECT scenario, n_robots, payback_months, daily_saving_usd,
       ROUND(payback_months / 12, 1) AS payback_years
FROM scenario_summary
ORDER BY payback_months ASC;

-- 7. Tasks completed on time by hour window (using arrival_s)
SELECT scenario,
       CAST(arrival_s / 3600 AS INTEGER) AS shift_hour,
       COUNT(*) AS tasks,
       SUM(on_time) AS ontime,
       ROUND(100.0 * SUM(on_time) / COUNT(*), 1) AS sla_pct
FROM task_log
GROUP BY scenario, shift_hour
ORDER BY scenario, shift_hour;
