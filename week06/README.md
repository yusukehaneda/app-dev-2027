# 第6回　大規模なプログラム（教科書 第5章）

## 今日のゴール

- `app.py` を **役割ごとのファイル** に分ける（`db.py`：データ、`messages.py`：文言）
- 画面の文言を **日本語と英語で切り替え** られるようにする（`/events?lang=en`）

開始時点のコード：[week05/finish](../week05/finish)

## 演習（28分）

### 1. DB 処理を db.py に移す（10分）

新しいファイル `db.py` を作る。

```python
import sqlite3

DB_NAME = 'events.db'


def get_db():
    """データベースにつなぐ"""
    con = sqlite3.connect(DB_NAME)
    con.row_factory = sqlite3.Row
    return con
```

`app.py` から `get_db()` の関数と `import sqlite3` を消し、代わりに先頭に次を足す。

```python
from db import get_db
```

`flask run` して、前と同じように動けば成功。

> `NameError: name 'get_db' is not defined` が出たら、`from db import get_db` を書き忘れています。**エラーメッセージの「何という名前が見つからないか」** を読もう。

### 2. メッセージカタログを作る（8分）

新しいファイル `messages.py` を作る。

```python
# messages.py：画面に出す文言（メッセージカタログ）。コードではなく「リソース」
MESSAGES = {
    'ja': {'title': 'イベント一覧', 'empty': 'イベントはありません'},
    'en': {'title': 'Events', 'empty': 'No events yet'},
}
```

### 3. ?lang=en で切り替える（7分）

`app.py` の先頭に `from messages import MESSAGES` を足し、`/events` を書きかえる。

```python
@app.route('/events')
def events():
    lang = request.args.get('lang', 'ja')
    msg = MESSAGES.get(lang, MESSAGES['ja'])   # 知らない言語なら日本語
    with get_db() as con:
        rows = con.execute('SELECT * FROM events').fetchall()
    return render_template('events.html', events=rows, msg=msg)
```

`templates/events.html` の見出しを置きかえる。

```html
  <title>{{ msg.title }}</title>
  ...
  <h1>{{ msg.title }}</h1>
  <p><a href="/events?lang=ja">日本語</a> | <a href="/events?lang=en">English</a></p>
  <ul>
  {% for e in events %}
    <li>{{ e.date }}　{{ e.title }}</li>
  {% else %}
    <li>{{ msg.empty }}</li>
  {% endfor %}
  </ul>
```

`{% else %}` は「1件もなかったとき」に表示されます。

http://127.0.0.1:5000/events?lang=en を開く。

### 4. ファイル構成を確かめる（3分）

```
appdev/
├── app.py          画面（ルート）       ← Controller
├── db.py           データ               ← Model
├── messages.py     文言（リソース）
├── square.py
├── init_db.py
├── events.db
├── requirements.txt
├── static/
└── templates/
    └── events.html                      ← View
```

### 早く終わった人

- `messages.py` に3つ目の言語を足す
- 日付の書き方を言語で変える（`12/10` と `Dec 10`）

## 提出（manaba）

- `/events?lang=en` の画面のスクリーンショット
- ファイル構成（エクスプローラーや VS Code の画面）
- 振り返り3行：分けてよかったこと・面倒だったこと

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `NameError: name 'get_db' is not defined` | `from db import get_db` がない |
| `ImportError: cannot import name 'MESSAGES'` | `messages.py` の中の名前のつづりを確認（大文字） |
| 英語にならない | URL の `?lang=en` のつづり、`messages.py` の `'en'` を確認 |
| `jinja2.exceptions.UndefinedError: 'msg' is undefined` | `render_template(..., msg=msg)` を書き忘れ |

完成コード：[finish/](finish)
