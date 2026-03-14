import sqlite3

DB = "leads.db"


def init_db():

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS leads(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        phone TEXT,
        name TEXT,
        interest TEXT
    )
    """)

    conn.commit()
    conn.close()


def update_interest(phone, interest):

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE leads SET interest=? WHERE phone=?",
        (interest, phone)
    )

    conn.commit()
    conn.close()