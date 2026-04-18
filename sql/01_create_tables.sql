CREATE TABLE IF NOT EXISTS task_log (
    task_id       INTEGER,
    scenario      TEXT,
    day           INTEGER,
    arrival_s     REAL,
    start_s       REAL,
    finish_s      REAL,
    wait_s        REAL,
    service_s     REAL,
    intervention  INTEGER,
    on_time       INTEGER,
    success       INTEGER
);

CREATE TABLE IF NOT EXISTS daily_kpis (
    scenario              TEXT,
    day                   INTEGER,
    n_tasks               INTEGER,
    n_ontime              INTEGER,
    n_success             INTEGER,
    n_interventions       INTEGER,
    sla_pct               REAL,
    avg_wait_s            REAL,
    max_wait_s            REAL,
    peak_queue            INTEGER,
    daily_cost            REAL,
    cost_per_success      REAL,
    manual_cost_per_task  REAL,
    PRIMARY KEY (scenario, day)
);

CREATE TABLE IF NOT EXISTS scenario_summary (
    scenario              TEXT PRIMARY KEY,
    n_robots              INTEGER,
    n_operators           INTEGER,
    avg_daily_tasks       REAL,
    avg_daily_success     REAL,
    avg_sla_pct           REAL,
    avg_wait_s            REAL,
    avg_cost_per_success  REAL,
    avg_peak_queue        REAL,
    payback_months        REAL,
    daily_saving_usd      REAL
);
