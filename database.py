import sqlite3
from skills import split_skills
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

def get_history():
    conn = sqlite3.connect(DB_FILE)
    rows = conn.execute(
        "SELECT id, score, matched, missing FROM job_checks ORDER BY id DESC"
    ).fetchall()
    conn.close()

    history = []
    for row in rows:
        history.append({
            "id": row[0],
            "score": row[1],
            "matched":  split_skills(row[2]),
            "missing":  split_skills(row[3]),
        })
    return history