"""SQLite repository functions. No business rules belong in this module."""

import sqlite3
from typing import Any


def _rows_to_dicts(rows: list[sqlite3.Row]) -> list[dict[str, Any]]:
    return [dict(row) for row in rows]


def list_quotes(connection: sqlite3.Connection) -> list[dict[str, Any]]:
    rows = connection.execute(
        "SELECT id, text, author FROM quotes ORDER BY id"
    ).fetchall()
    return _rows_to_dicts(rows)


def get_quote(connection: sqlite3.Connection, quote_id: int) -> dict[str, Any] | None:
    row = connection.execute(
        "SELECT id, text, author FROM quotes WHERE id = ?", (quote_id,)
    ).fetchone()
    return dict(row) if row else None


def get_random_quote(
    connection: sqlite3.Connection, exclude_id: int | None = None
) -> dict[str, Any] | None:
    if exclude_id is None:
        row = connection.execute(
            "SELECT id, text, author FROM quotes ORDER BY RANDOM() LIMIT 1"
        ).fetchone()
    else:
        row = connection.execute(
            """
            SELECT id, text, author
            FROM quotes
            WHERE id != ?
            ORDER BY RANDOM()
            LIMIT 1
            """,
            (exclude_id,),
        ).fetchone()
    return dict(row) if row else None
