import sqlite3
from datetime import date

DB_NAME = "steam.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS game_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            appid INTEGER,
            name TEXT,
            genre TEXT,
            rank INTEGER,
            last_week_rank INTEGER,
            stat_date TEXT,
            UNIQUE(appid, stat_date)
        )
    """)

    conn.commit()
    conn.close()

def insert_stat(appid, name, genre, rank, last_week_rank):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        INSERT OR IGNORE INTO game_stats
        (appid, name, genre, rank, last_week_rank, stat_date)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        appid,
        name,
        genre,
        rank,
        last_week_rank,
        date.today().isoformat()
    ))

    conn.commit()
    conn.close()

def get_top_trends(limit=5):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        SELECT
            name,
            genre,
            last_week_rank,
            rank,
            (last_week_rank - rank) AS trend
        FROM game_stats
        WHERE last_week_rank > 0
        ORDER BY trend DESC
        LIMIT ?
    """, (limit,))

    rows = cur.fetchall()
    conn.close()
    return rows

def get_trends_for_chart():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        SELECT
            name,
            (last_week_rank - rank) AS trend
        FROM game_stats
        WHERE last_week_rank > 0
        ORDER BY trend DESC
        LIMIT 5
    """)

    rows = cur.fetchall()
    conn.close()
    return rows