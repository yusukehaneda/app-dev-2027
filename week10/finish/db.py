"""データベースを扱う部品"""
import sqlite3

DB_NAME = 'events.db'


def get_db():
    """データベースにつなぐ"""
    con = sqlite3.connect(DB_NAME)
    con.row_factory = sqlite3.Row
    return con
