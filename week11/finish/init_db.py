"""データベース（events.db）を作る。最初に1回だけ実行する"""
import sqlite3

with sqlite3.connect('events.db') as con:
    con.execute('CREATE TABLE IF NOT EXISTS events ('
                'id INTEGER PRIMARY KEY, title TEXT, date TEXT)')
    count = con.execute('SELECT COUNT(*) FROM events').fetchone()[0]
    if count == 0:   # 2回実行しても、同じイベントが増えないように
        con.execute('INSERT INTO events (title, date) VALUES (?, ?)',
                    ('ゼミ合宿の説明会', '12/10'))
        con.execute('INSERT INTO events (title, date) VALUES (?, ?)',
                    ('サークル新歓ミーティング', '12/15'))

print('events.db を作りました')
