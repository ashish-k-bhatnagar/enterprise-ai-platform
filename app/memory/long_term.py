"""Durable user memory in PostgreSQL (psycopg 3)."""
import os

import psycopg

DDL = """CREATE TABLE IF NOT EXISTS long_term_memory (
    user_id TEXT, key TEXT, value TEXT, updated_at TIMESTAMPTZ DEFAULT now(),
    PRIMARY KEY (user_id, key))"""


class LongTermMemory:
    def __init__(self, dsn: str | None = None) -> None:
        self.dsn = dsn or os.getenv("POSTGRES_DSN")

    def _conn(self):
        return psycopg.connect(self.dsn, autocommit=True)

    def setup(self) -> None:
        with self._conn() as c:
            c.execute(DDL)

    def remember(self, user_id: str, key: str, value: str) -> None:
        with self._conn() as c:
            c.execute(
                "INSERT INTO long_term_memory (user_id, key, value) VALUES (%s, %s, %s) "
                "ON CONFLICT (user_id, key) DO UPDATE SET value = EXCLUDED.value, updated_at = now()",
                (user_id, key, value),
            )

    def recall(self, user_id: str) -> dict[str, str]:
        with self._conn() as c:
            rows = c.execute("SELECT key, value FROM long_term_memory WHERE user_id = %s", (user_id,)).fetchall()
        return dict(rows)
