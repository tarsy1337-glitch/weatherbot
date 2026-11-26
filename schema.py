import sqlite3
import os
from dotenv import load_dotenv
load_dotenv()

db_name = os.environ.get("DB_NAME") or "default.db"

conn = sqlite3.connect(db_name)
cursor = conn.cursor()

def init():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS remind (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            city_name TEXT,
            latitude REAL,
            longitude REAL
        )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init()