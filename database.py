
import sqlite3
import json
from pathlib import Path
from modules.sample_data import get_demo_case
from modules.additional_cases import get_additional_cases

DB_PATH = Path(__file__).parent / "data" / "cases.db"


def connect():
    DB_PATH.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize():
    with connect() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS cases (
                case_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                payload TEXT NOT NULL
            )
        """)

        exists = con.execute(
            "SELECT 1 FROM cases WHERE case_id = ?",
            ("CASE-001",)
        ).fetchone()

        if not exists:
            case = get_demo_case()
            con.execute(
                "INSERT INTO cases VALUES (?, ?, ?)",
                (case["id"], case["title"], json.dumps(case))
            )
        for case in get_additional_cases():
            case_exists = con.execute(
                "SELECT 1 FROM cases WHERE case_id = ?",
                (case["id"],)
            ).fetchone()

            if not case_exists:
                con.execute(
                    "INSERT INTO cases VALUES (?, ?, ?)",
                    (case["id"], case["title"], json.dumps(case))
                )

def save_case(case):
    """Save a new case or update an existing case."""
    initialize()

    with connect() as con:
        con.execute(
            """
            INSERT OR REPLACE INTO cases
            (case_id, title, payload)
            VALUES (?, ?, ?)
            """,
            (
                case["id"],
                case["title"],
                json.dumps(case)
            )
        )


def list_cases():
    """Return the IDs and titles of all saved cases."""
    initialize()

    with connect() as con:
        rows = con.execute(
            "SELECT case_id, title FROM cases ORDER BY case_id"
        ).fetchall()

    return [
        {"id": row[0], "title": row[1]}
        for row in rows
    ]


def load_case(case_id="CASE-001"):
    """Load a particular case using its ID."""
    initialize()

    with connect() as con:
        row = con.execute(
            "SELECT payload FROM cases WHERE case_id = ?",
            (case_id,)
        ).fetchone()

    return json.loads(row[0]) if row else None
