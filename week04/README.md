# 第4回　データの保存（教科書 第4章）

## 今日のゴール

イベントのデータをプログラムの中（変数）ではなく、**データベース（SQLite）** に保存する。アプリを再起動しても消えないことを確かめる。

開始時点のコード：[week03/finish](../week03/finish)

## 演習（28分）

### 1. JSON ファイルに保存してみる（5分）

`save_json.py` を作って実行する。

```python
import json

events = [
    {'title': 'ゼミ合宿の説明会', 'date': '12/10'},
    {'title': 'サークル新歓ミーティング', 'date': '12/15'},
]

# 書き込み（w は上書き）
with open('events.json', 'w', encoding='utf-8') as f:
    json.dump(events, f, ensure_ascii=False, indent=2)

# 読み込み
with open('events.json', 'r', encoding='utf-8') as f:
    loaded = json.load(f)

for e in loaded:
    print(e['date'], e['title'])
```

```
py save_json.py
```

できた `events.json` を VS Code で開いてみよう。プログラムが終わってもファイルは残っている＝**永続化**。

### 2. データベースを作る（8分）

`init_db.py` を作って **1回だけ** 実行する。

```python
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
```

```
py init_db.py
```

`events.db` というファイルができる。これが **ファイル1つのデータベース**。

> 2回実行すると、同じイベントが2つずつになります。やり直したいときは `events.db` を消してからもう一度。

### 3. 一覧をデータベースから表示する（10分）

`app.py` の先頭に `import sqlite3` を足し、`EVENTS = [...]` を消して、`/events` を次のように書きかえる。

```python
@app.route('/events')
def events():
    # プログラムの中の EVENTS ではなく、データベースから取り出す
    with sqlite3.connect('events.db') as con:
        con.row_factory = sqlite3.Row
        rows = con.execute('SELECT * FROM events').fetchall()
    return render_template('events.html', events=rows)
```

テンプレート（`events.html`）は **前回のまま** で動きます。`row_factory` を設定したので、`e.title` のように列の名前で取り出せるからです。

### 4. 再起動しても消えないことを確かめる（5分）

Ctrl + C で止めて、もう一度 `flask run`。一覧が表示されれば成功。

### 早く終わった人

- `init_db.py` をまねて、イベントを1件追加する `add_event.py` を作る
- SQL の `SELECT * FROM events WHERE date = '12/10'` を試す
- `?` を使っている理由を予想しておく（第12回で答え合わせ）

## 提出（manaba）

- アプリを再起動したあとも表示される `/events` のスクリーンショット
- 振り返り3行：ファイルとデータベース、それぞれ向いている場面

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `sqlite3.OperationalError: no such table: events` | `init_db.py` を実行していない、または別のフォルダで実行した。`events.db` が `app.py` と同じフォルダにあるか確認 |
| 一覧が空 | `events.db` が空。`py init_db.py` |
| 日本語が文字化けする | `open()` に `encoding='utf-8'` を付け忘れ |
| `UnicodeDecodeError` | 同上 |

完成コード：[finish/](finish)
