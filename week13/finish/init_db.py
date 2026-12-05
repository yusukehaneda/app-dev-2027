"""データベース（events.db）を作り、サンプルのイベントを入れる。最初に1回だけ実行する"""
from db import get_db, init_db

init_db()
with get_db() as con:
    count = con.execute('SELECT COUNT(*) FROM events').fetchone()[0]
    if count == 0:
        con.execute('INSERT INTO events (title, date) VALUES (?, ?)',
                    ('ゼミ合宿の説明会', '2027-12-10'))
        con.execute('INSERT INTO events (title, date) VALUES (?, ?)',
                    ('サークル新歓ミーティング', '2027-12-15'))

print('events.db を作りました')
