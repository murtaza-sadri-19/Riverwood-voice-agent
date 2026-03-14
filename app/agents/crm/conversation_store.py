import sqlite3
from datetime import datetime

DB = "conversations.db"


def init_db():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS conversations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        phone TEXT,
        role TEXT,
        message TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_message(phone, role, message):

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO conversations(phone,role,message,timestamp) VALUES(?,?,?,?)",
        (phone, role, message, datetime.now().isoformat())
    )

    conn.commit()
    conn.close()    