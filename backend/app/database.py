from __future__ import annotations
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(os.getenv("PATHPILOT_DB", Path(__file__).resolve().parents[1] / "pathpilot.db"))


def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


@contextmanager
def get_db():
    conn = connect()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db():
    with get_db() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL, subject TEXT NOT NULL,
            score REAL NOT NULL, max_score REAL NOT NULL,
            study_hours REAL NOT NULL, attendance REAL NOT NULL,
            assignment_rate REAL NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL, category TEXT NOT NULL DEFAULT 'Learning',
            completed INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        """)
        if conn.execute("SELECT COUNT(*) FROM assessments").fetchone()[0] == 0:
            seed = [
                ("Data Structures Quiz", "Computer Science", 82, 100, 3.2, 88, .9),
                ("Python Fundamentals", "Programming", 76, 100, 2.6, 84, .85),
                ("Linear Algebra Test", "Mathematics", 69, 100, 2.0, 78, .75),
            ]
            conn.executemany("INSERT INTO assessments(title,subject,score,max_score,study_hours,attendance,assignment_rate) VALUES(?,?,?,?,?,?,?)", seed)
        if conn.execute("SELECT COUNT(*) FROM goals").fetchone()[0] == 0:
            conn.executemany("INSERT INTO goals(title,category) VALUES(?,?)", [
                ("Finish a Python mini project", "Projects"),
                ("Revise data structures for 30 minutes", "Study"),
                ("Update my technical resume", "Career"),
            ])
