"""Postgres storage. Same functions as the SQLite version, so app.py does not change."""
import os

import psycopg


def _connect():
    # DATABASE_URL is set by compose.yaml, never hard-code it
    return psycopg.connect(os.environ["DATABASE_URL"])


def init_db():
    with _connect() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS entries ("
            "id SERIAL PRIMARY KEY, "
            "timestamp TEXT NOT NULL, ip TEXT NOT NULL, "
            'event TEXT NOT NULL, "user" TEXT NOT NULL)'
        )


def save_entries(entries):
    """Save a list of parsed entries. Placeholders (%s) only: log data is untrusted."""
    with _connect() as conn:
        with conn.cursor() as cur:
            cur.executemany(
                'INSERT INTO entries (timestamp, ip, event, "user") VALUES (%s, %s, %s, %s)',
                [(e["timestamp"], e["ip"], e["event"], e["user"]) for e in entries],
            )


def get_entries():
    with _connect() as conn:
        rows = conn.execute(
            'SELECT timestamp, ip, event, "user" FROM entries ORDER BY id'
        ).fetchall()
    return [{"timestamp": t, "ip": i, "event": e, "user": u} for t, i, e, u in rows]