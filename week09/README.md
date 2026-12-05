# 第9回　エラー処理とテスト（教科書 第9章）

## 今日のゴール

- 想定外の入力でアプリが止まらないようにする（入力チェック、`try`〜`except`、404）
- **pytest** で自動テストを3つ書く

開始時点のコード：[week06/finish](../week06/finish)（第8回のバグハントとは別。第6回までの `appdev` フォルダを使う）

## 演習（33分）

### 1. 数でない入力を受け止める（準備運動）

`/square` を書きかえる。

```python
@app.route('/square')
def square_page():
    try:
        x = int(request.args.get('x', 0))
    except ValueError:                       # 「はたち」などの数でない入力
        return '<p>x には整数を入れてください</p>', 400
    return f'<h1>{x} の2乗は {square(x)}</h1>'
```

`/square?x=はたち` で止まらないことを確かめる。

### 2. イベントの追加と入力チェック（10分）

`app.py` の `from flask import ...` を次のようにする。

```python
from flask import Flask, abort, redirect, request, render_template, url_for
```

`/events` を、共通の関数を使う形に書きかえ、`/add` を足す。

```python
def show_events(error=None):
    """イベント一覧の画面を作る（/events と /add で共通）"""
    lang = request.args.get('lang', 'ja')
    msg = MESSAGES.get(lang, MESSAGES['ja'])
    with get_db() as con:
        rows = con.execute('SELECT * FROM events').fetchall()
    return render_template('events.html', events=rows, msg=msg, error=error)


@app.route('/events')
def events():
    return show_events()


@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title', '').strip()
    date = request.form.get('date', '').strip()
    if not title:                                       # 入力チェック
        return show_events(error='タイトルを入力してください')
    with get_db() as con:
        con.execute('INSERT INTO events (title, date) VALUES (?, ?)', (title, date))
    return redirect(url_for('events'))
```

`templates/events.html` の `</ul>` の下にフォームを足す。

```html
  <h2>イベントを追加</h2>
  {% if error %}<p style="color: red">{{ error }}</p>{% endif %}
  <form method="post" action="/add">
    タイトル <input name="title">
    日付 <input name="date" placeholder="12/24">
    <button>追加</button>
  </form>
```

タイトルを空のまま「追加」を押して、メッセージが出ることを確かめる。

### 3. 存在しないイベントは 404（5分）

イベントの詳細ページと、404 のページを足す。

```python
@app.route('/events/<int:event_id>')
def event_detail(event_id):
    with get_db() as con:
        row = con.execute('SELECT * FROM events WHERE id = ?', (event_id,)).fetchone()
    if row is None:
        abort(404)                                      # 見つかりません
    return render_template('event.html', event=row)


@app.errorhandler(404)
def not_found(e):
    return '<h1>ページが見つかりません</h1><p><a href="/events">イベント一覧へ</a></p>', 404
```

`templates/event.html` を作る。

```html
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <title>{{ event.title }}</title>
</head>
<body>
  <h1>{{ event.title }}</h1>
  <p>日付：{{ event.date }}</p>
  <p><a href="/events">一覧に戻る</a></p>
</body>
</html>
```

一覧のタイトルをリンクにする（`events.html` の `<li>` の行）：

```html
    <li>{{ e.date }}　<a href="/events/{{ e.id }}">{{ e.title }}</a></li>
```

`/events/1` と `/events/999` を開いて確かめる。

### 4. 自動テストを書く（13分）

```
pip install pytest
```

`test_app.py` を作る。

```python
from app import app


def test_events_page():
    client = app.test_client()
    res = client.get('/events')
    assert res.status_code == 200


def test_not_found():
    client = app.test_client()
    res = client.get('/events/999')
    assert res.status_code == 404


def test_empty_title():
    client = app.test_client()
    res = client.post('/add', data={'title': '', 'date': '12/10'})
    assert 'タイトルを入力してください' in res.get_data(as_text=True)
```

```
pytest -v
```

`3 passed` と出れば成功。

### 5. わざと壊してみる（5分）＝ 回帰テスト

`app.py` の `'タイトルを入力してください'` を `'タイトルがありません'` に変えて、もう一度 `pytest -v`。**FAILED** になることを確かめたら元に戻す。

テストがあれば、直したときに「前にできていたことができなくなった」にすぐ気づけます。

### 早く終わった人

- タイトルが100文字を超えたらエラーにする。そのテストも書く
- TDD：先にテストを書いてから、日付が `12/24` の形かチェックする関数を作る

## 提出（manaba）

- `pytest -v` の結果のスクリーンショット（3つ passed）
- 振り返り3行：自分のアプリで起きそうな「想定外」

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `pytest` が見つからない | activate してから `pip install pytest` |
| テストで `no such table` | `test_app.py` と同じフォルダに `events.db` がない。`py init_db.py` |
| `405 Method Not Allowed` | `/add` をブラウザのアドレス欄で開いた。`/add` は POST だけ（フォームから送る） |
| `BuildError: Could not build url for endpoint 'events'` | `url_for('events')` の名前は **関数の名前** |

完成コード：[finish/](finish)
