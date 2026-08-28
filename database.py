"""
database.py - Handles SQLite database initialization, storage, and retrieval.
"""

import sqlite3
from typing import List, Tuple

DB_NAME = "bmi_tracker.db"


def init_db() -> None:
    """Creates the SQLite database table if it doesn't already exist."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bmi_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                weight REAL NOT NULL,
                height REAL NOT NULL,
                bmi REAL NOT NULL,
                category TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


def save_record(name: str, age: int, weight: float, height_cm: float, bmi: float, category: str) -> None:
    """Inserts a new BMI record into the database."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO bmi_records (name, age, weight, height, bmi, category)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, age, weight, height_cm, bmi, category))
        conn.commit()


def get_all_records() -> List[Tuple]:
    """Retrieves all historical BMI records ordered by newest first."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, name, age, weight, height, bmi, category, strftime('%Y-%m-%d %H:%M', timestamp)
            FROM bmi_records
            ORDER BY id DESC
        """)
        return cursor.fetchall()


def get_records_by_name(name: str) -> List[Tuple]:
    """Retrieves all BMI records for a specific user ordered chronologically."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT strftime('%m-%d %H:%M', timestamp), bmi
            FROM bmi_records
            WHERE LOWER(name) = LOWER(?)
            ORDER BY id ASC
        """, (name.strip(),))
        return cursor.fetchall()