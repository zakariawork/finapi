import sqlite3
from pathlib import Path
from typing import Any

DB_PATH = Path("data/sentiment.db")


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                ticker TEXT,
                sentiment TEXT NOT NULL,
                confidence REAL NOT NULL,
                positive_score REAL NOT NULL,
                neutral_score REAL NOT NULL,
                negative_score REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()


def insert_analysis(
    text: str,
    ticker: str | None,
    result: dict[str, Any],
) -> int:
    init_db()

    scores = result["scores"]

    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO analyses (
                text,
                ticker,
                sentiment,
                confidence,
                positive_score,
                neutral_score,
                negative_score
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                text,
                ticker,
                result["sentiment"],
                result["confidence"],
                scores["positive"],
                scores["neutral"],
                scores["negative"],
            ),
        )
        conn.commit()
        return int(cursor.lastrowid)


def fetch_analyses(limit: int = 100) -> list[dict[str, Any]]:
    init_db()

    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT *
            FROM analyses
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()

    return [dict(row) for row in rows]
