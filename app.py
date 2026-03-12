import os
from pathlib import Path
import pandas as pd
import sqlite3 as db

DB_PATH = Path("output/pybudget.db")


# todo: open csvs from apple wallet
# todo: open csvs from chase

# todo: store certain fields in database

# todo: create database

# todo: calculate some sort of incremental, i.e. if tomorrows csv contains some of the same records as yesterday's we should only enter the new ones

# todo: categorize/apply-tags-to transactions




def ensure_db(path: Path = DB_PATH) -> None:
    """Ensure the SQLite database file exists and has a basic schema.

    This will create the parent directory if needed, create the database file
    (by connecting to it), and create a minimal `transactions` table if it
    does not already exist.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    conn = db.connect(path.as_posix())
    try:
        if not exists:
            cur = conn.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date DATE,
                    description TEXT,
                    amount REAL,
                    source TEXT
                )
                """
            )
            conn.commit()
    finally:
        conn.close()


if __name__ == "__main__":
    # Ensure DB exists and has a minimal schema
    ensure_db()
    print(f"Database ready at: {DB_PATH}")