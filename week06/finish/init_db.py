# init_db.py：データベース（events.db）を作る。最初に1回だけ実行する
import sqlite3

with sqlite3.connect('events.db') as con:
    con.execute('CREATE TABLE IF NOT EXISTS events ('
                'id INTEGER PRIMARY KEY, title TEXT, date TEXT)')
    con.execute('INSERT INTO events (title, date) VALUES (?, ?)',
                ('ゼミ合宿の説明会', '12/10'))
    con.execute('INSERT INTO events (title, date) VALUES (?, ?)',
                ('サークル新歓ミーティング', '12/15'))
    # con.commit() は with を抜けるときに自動で行われる

print('events.db を作りました')
