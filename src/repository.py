"""Session-local, bounded SQLite event store with parameterized SQL."""

import sqlite3
from datetime import datetime

from src.models import Event


class EventRepository:
    def __init__(self, capacity: int = 1000):
        if type(capacity) is not int or not 1 <= capacity <= 1000:
            raise ValueError("Capacity must be between 1 and 1000.")
        self.capacity = capacity
        self._db = sqlite3.connect(":memory:", check_same_thread=False)
        self._db.execute("""
            CREATE TABLE events (
                id INTEGER PRIMARY KEY,
                timestamp TEXT NOT NULL,
                agent TEXT NOT NULL,
                tool TEXT NOT NULL,
                outcome TEXT NOT NULL,
                latency_ms INTEGER NOT NULL,
                input_tokens INTEGER NOT NULL,
                output_tokens INTEGER NOT NULL
            )
        """)

    def append(self, event: Event) -> None:
        with self._db:
            self._db.execute(
                """INSERT INTO events
                   (timestamp, agent, tool, outcome, latency_ms, input_tokens, output_tokens)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (
                    event.timestamp.isoformat(),
                    event.agent,
                    event.tool,
                    event.outcome,
                    event.latency_ms,
                    event.input_tokens,
                    event.output_tokens,
                ),
            )
            self._db.execute(
                """DELETE FROM events WHERE id NOT IN
                   (SELECT id FROM events ORDER BY id DESC LIMIT ?)""",
                (self.capacity,),
            )

    def list(self) -> list[Event]:
        rows = self._db.execute(
            """SELECT timestamp, agent, tool, outcome, latency_ms, input_tokens,
               output_tokens FROM events ORDER BY id DESC"""
        ).fetchall()
        return [Event(datetime.fromisoformat(row[0]), *row[1:]) for row in rows]

    def clear(self) -> None:
        with self._db:
            self._db.execute("DELETE FROM events")
