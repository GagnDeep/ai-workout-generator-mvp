"""
SQLite persistence layer for saving generated workout plans.
"""
import sqlite3
import json
from pathlib import Path
from datetime import datetime, timezone
from app.models import WorkoutPlan

DB_PATH = Path(__file__).parent.parent / "data" / "workouts.db"


def _get_conn() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    _init_db(conn)
    return conn


def _init_db(conn: sqlite3.Connection) -> None:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS workout_plans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            goal TEXT NOT NULL,
            experience TEXT NOT NULL,
            days_per_week INTEGER NOT NULL,
            plan_json TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS api_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ts TEXT NOT NULL,
            method TEXT NOT NULL,
            path TEXT NOT NULL,
            status INTEGER
        )
    """)
    conn.commit()


def save_plan(plan: WorkoutPlan) -> int:
    conn = _get_conn()
    cur = conn.execute(
        """
        INSERT INTO workout_plans (created_at, goal, experience, days_per_week, plan_json)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            datetime.now(timezone.utc).isoformat(),
            plan.goal,
            plan.experience,
            plan.days_per_week,
            plan.model_dump_json(),
        ),
    )
    conn.commit()
    plan_id = cur.lastrowid
    conn.close()
    return plan_id


def get_plan(plan_id: int) -> WorkoutPlan | None:
    conn = _get_conn()
    row = conn.execute(
        "SELECT plan_json FROM workout_plans WHERE id = ?", (plan_id,)
    ).fetchone()
    conn.close()
    if not row:
        return None
    return WorkoutPlan.model_validate_json(row["plan_json"])


def list_plans(limit: int = 20) -> list[sqlite3.Row]:
    conn = _get_conn()
    rows = conn.execute(
        "SELECT id, created_at, goal, experience, days_per_week "
        "FROM workout_plans ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()
    return rows


def log_request(method: str, path: str, status: int) -> None:
    conn = _get_conn()
    conn.execute(
        "INSERT INTO api_logs (ts, method, path, status) VALUES (?, ?, ?, ?)",
        (datetime.now(timezone.utc).isoformat(), method, path, status),
    )
    conn.commit()
    conn.close()
