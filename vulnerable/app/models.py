import sqlite3
from pathlib import Path

DB_PATH = Path("data/app.db")

def get_conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            email TEXT UNIQUE,
            password TEXT,
            is_admin INTEGER DEFAULT 0
        );
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT,
            token TEXT,
            status TEXT
        );
        """
    )
    conn.commit()

def seed():
    conn = get_conn()
    cur = conn.cursor()
    users = [
        ("robert", "robert@acmeitsupport.thm", "Password123", 0),
        ("admin", "admin@lab.local", "Admin123", 1),
        ("alice", "alice@lab.local", "Alice123", 0),
    ]
    for u in users:
        try:
            cur.execute(
                "INSERT INTO users(username,email,password,is_admin) VALUES (?,?,?,?)",
                u,
            )
        except sqlite3.IntegrityError:
            pass
    conn.commit()
