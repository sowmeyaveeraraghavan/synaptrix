import sqlite3

DB_NAME = "synaptrix.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS incidents (
        id TEXT PRIMARY KEY,
        title TEXT,
        summary TEXT,
        intent TEXT,
        confidence INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS timeline (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        incident_id TEXT,
        event TEXT,
        FOREIGN KEY (incident_id) REFERENCES incidents(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS responses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        incident_id TEXT,
        action TEXT,
        FOREIGN KEY (incident_id) REFERENCES incidents(id)
    )
    """)

    conn.commit()
    conn.close()
