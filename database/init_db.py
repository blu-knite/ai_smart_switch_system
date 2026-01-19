import sqlite3
from config import DB_PATH

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    board_id INTEGER,
    switch_id TEXT,
    event TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS sessions (
    board_id INTEGER,
    switch_id TEXT,
    start_time TEXT,
    end_time TEXT,
    duration INTEGER
)
""")

conn.commit()
conn.close()
print("Database initialized")