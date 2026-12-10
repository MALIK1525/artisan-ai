"""Database helpers: create/open the ARTISAN AI SQLite database."""
from __future__ import annotations
import sqlite3
from pathlib import Path

SCHEMA_PATH = Path(__file__).with_name("schema.sql")
DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "knowledge_base" / "artisan.db"


def connect(db_path: Path = DEFAULT_DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: Path = DEFAULT_DB_PATH) -> list[str]:
    """Create tables if missing (never drops data). Returns table names."""
    try:
        conn = connect(db_path)
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        conn.commit()
        rows = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name").fetchall()
        conn.close()
        return [r["name"] for r in rows]
    except (sqlite3.Error, OSError) as exc:
        raise RuntimeError(f"Could not initialise database at {db_path}: {exc}") from exc


if __name__ == "__main__":
    print("\n".join(init_db()))
