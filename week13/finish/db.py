"""データベースを扱う部品（Model）"""
import os
import sqlite3

# ふだんは同じフォルダの events.db。サーバーでは環境変数 DB_PATH で場所を変える
DB_NAME = os.environ.get('DB_PATH', 'events.db')

SCHEMA = '''
CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY,
    username      TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS events (
    id       INTEGER PRIMARY KEY,
    title    TEXT NOT NULL,
    date     TEXT,
    owner_id INTEGER REFERENCES users(id)
);
CREATE TABLE IF NOT EXISTS answers (
    id       INTEGER PRIMARY KEY,
    event_id INTEGER NOT NULL REFERENCES events(id),
    name     TEXT NOT NULL,
    status   TEXT NOT NULL
);
'''


def get_db():
    """データベースにつなぐ"""
    con = sqlite3.connect(DB_NAME)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    """表がなければ作る"""
    with get_db() as con:
        con.executescript(SCHEMA)
