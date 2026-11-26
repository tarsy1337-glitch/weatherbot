import sqlite3
import os
from dotenv import load_dotenv
load_dotenv()

db_name = os.environ.get("DB_NAME") or "default.db"

class Db:
    def __init__(self):
        self.conn = sqlite3.connect(db_name)
        self.conn.row_factory = sqlite3.Row 
        self.cursor = self.conn.cursor()

    def create_remind(self, user_id, city_name, lat, lon):
        self.cursor.execute(
            """
                INSERT INTO remind (user_id, city_name, longitude, latitude) VALUES (?, ?, ?, ?)
            """,
            (user_id, city_name, lat, lon)
        )
        self.commit()
        self.close()

    def get_reminds(self):
        return self.cursor.execute(
            "SELECT user_id, city_name, latitude, longitude FROM remind",
        )

    def close(self):
        self.conn.close()

    def commit(self):
        self.conn.commit()