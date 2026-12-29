import json
import sqlite3
from contextlib import closing

from core.config import DB_PATH

TABLE = "CREATE TABLE IF NOT EXISTS meetings (id INTEGER PRIMARY KEY, day TEXT, summary TEXT, tasks TEXT)"


def save_meeting(day: str, summary: str, tasks: list, path: str = DB_PATH):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute(TABLE)
        db.execute("INSERT INTO meetings (day, summary, tasks) VALUES (?, ?, ?)",
                   (day, summary, json.dumps(tasks)))


def load_meetings(path: str = DB_PATH) -> list:
    with closing(sqlite3.connect(path)) as db, db:
        db.execute(TABLE)
        rows = db.execute("SELECT day, summary, tasks FROM meetings ORDER BY id DESC").fetchall()
    return [{"day": d, "summary": s, "tasks": json.loads(t)} for d, s, t in rows]
