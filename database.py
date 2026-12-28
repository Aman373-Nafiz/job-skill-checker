import sqlite3
from pathlib import Path

# Keep the database file next to this file
DB_FILE = Path(__file__).parent / "job_checks.db"


def create_table():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS job_checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            score INTEGER,
            matched TEXT,
            missing TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_check(result):
    conn = sqlite3.connect(DB_FILE)
    conn.execute(
        "INSERT INTO job_checks (score, matched, missing) VALUES (?, ?, ?)",
        (result["score"], ",".join(result["matched"]), ",".join(result["missing"])),
    )
    conn.commit()
    conn.close()