"""A tiny SQLite cache: same log text + same settings = reuse the old answer."""

import hashlib
import json
import logging
import sqlite3
from pathlib import Path
from typing import Any

log = logging.getLogger(__name__)

# Bump this whenever Summary.to_dict() changes shape, so old entries are ignored.
CACHE_FORMAT = 2

SCHEMA = """
CREATE TABLE IF NOT EXISTS summaries (
    key        TEXT PRIMARY KEY,
    source     TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    summary    TEXT NOT NULL
)
"""


def make_key(text: str, settings: dict[str, Any]) -> str:
    """Hash the log text together with the settings that change the result."""
    h = hashlib.sha256(f"tallyho-cache-v{CACHE_FORMAT}\n".encode())
    h.update(text.encode("utf-8"))
    h.update(json.dumps(settings, sort_keys=True).encode("utf-8"))
    return h.hexdigest()


class Cache:
    """Store and fetch summaries by key. Use as a context manager."""

    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(path)
        self.conn.execute(SCHEMA)

    def get(self, key: str) -> dict[str, Any] | None:
        row = self.conn.execute("SELECT summary FROM summaries WHERE key = ?", (key,)).fetchone()
        if row is None:
            log.debug("cache miss %s", key[:12])
            return None
        log.debug("cache hit %s", key[:12])
        result: dict[str, Any] = json.loads(row[0])
        return result

    def put(self, key: str, source: str, summary: dict[str, Any]) -> None:
        with self.conn:  # commits on success, rolls back on error
            self.conn.execute(
                "INSERT OR REPLACE INTO summaries (key, source, summary) VALUES (?, ?, ?)",
                (key, source, json.dumps(summary)),
            )

    def close(self) -> None:
        self.conn.close()

    def __enter__(self) -> "Cache":
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()
