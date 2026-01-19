import sqlite3
from config import DB_PATH

def get_conn():
    return sqlite3.connect(DB_PATH)

def insert_log(conn, log):
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO logs (timestamp, board_id, switch_id, event)
    VALUES (?, ?, ?, ?)
    """, (log["timestamp"].isoformat(), log["board_id"], log["switch_id"], log["event"]))
    conn.commit()

def insert_session(conn, session):
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO sessions (board_id, switch_id, start_time, end_time, duration)
    VALUES (?, ?, ?, ?, ?)
    """, (session["board_id"], session["switch_id"], session["start"].isoformat(), session["end"].isoformat(), session["duration"]))
    conn.commit()