# 第12回　Webアプリの構築・基礎（教科書 3.3.4〜3.3.5、7.4）

## 今日のゴール

**自分のアプリの「登録」と「一覧」を動かす。**

第7回の企画シートをもとに、これまでの部品（テンプレート、SQLite、`get_db()`、入力チェック、テスト、GitHub）を組み合わせて作ります。

開始時点のコード：[week11/finish](../week11/finish)（自分のリポジトリ）
見本：[finish/](finish)（イベント出欠アプリの「登録・一覧・出欠の回答」）

題材が決まらない人は、見本と同じイベント出欠アプリに **出欠の回答** を足すところから始めてください。

## 演習（42分）

### 1. 表（テーブル）を決める（5分）

企画シートの「データ」から、表の列を決めて `db.py` に書く。見本では表が2つです。

```python
SCHEMA = '''
CREATE TABLE IF NOT EXISTS events (
    id    INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    date  TEXT
);
CREATE TABLE IF NOT EXISTS answers (
    id       INTEGER PRIMARY KEY,
    event_id INTEGER NOT NULL REFERENCES events(id),
    name     TEXT NOT NULL,
    status   TEXT NOT NULL
);
'''


def init_db():
    """表がなければ作る"""
    with get_db() as con:
        con.executescript(SCHEMA)
```

回答の表に名前を持たせ、イベントの情報は `event_id` で結びつけます（第4回の **正規化**）。

表を変えたら、古い `events.db` を消して `py init_db.py` をやり直す。

### 2. 共通の枠：base.html（5分）

全ページに共通のヘッダーを `templates/base.html` に書き、各ページは中身だけを書きます（第5回の **括り出し** のテンプレート版）。

```html
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{% block title %}イベント出欠アプリ{% endblock %}</title>
</head>
<body>
  <header><a href="{{ url_for('events') }}">イベント出欠アプリ</a></header>
  <main>
    {% block content %}{% endblock %}
  </main>
</body>
</html>
```

```html
{% extends 'base.html' %}
{% block content %}
  <h1>イベント一覧</h1>
  ...
{% endblock %}
```

### 3. 登録画面：GET で画面、POST で登録（15分）

```python
@app.route('/events/new', methods=['GET', 'POST'])
def new_event():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        date = request.form.get('date', '').strip()
        if not title:
            return render_template('new.html', error='タイトルを入力してください',
                                   title=title, date=date)
        with get_db() as con:
            con.execute('INSERT INTO events (title, date) VALUES (?, ?)', (title, date))
        return redirect(url_for('events'))      # 再読み込みで二重登録しないように
    return render_template('new.html')
```

`templates/new.html`：

```html
{% extends 'base.html' %}
{% block content %}
  <h1>イベントを登録する</h1>
  {% if error %}<p class="error">{{ error }}</p>{% endif %}
  <form method="post">
    <label>タイトル <input name="title" value="{{ title or '' }}"></label>
    <label>日付 <input name="date" type="date" value="{{ date or '' }}"></label>
    <button>登録</button>
  </form>
{% endblock %}
```

ポイント：

- **データを変える操作は POST**。読むだけなら GET
- 登録のあと `redirect` する（ブラウザの再読み込みで二重に登録されないように）
- 値は必ず `?`（プレースホルダ）で渡す（**SQLインジェクション** 対策）

### 4. 一覧画面（10分）

一覧に「登録する」へのリンクを置き、各行から詳細ページ（`/events/<id>`）へ行けるようにする。見本：[app.py](finish/app.py)、[events.html](finish/templates/events.html)、[event.html](finish/templates/event.html)

### 5. 安全か確かめる（7分）

1. タイトルを空にして登録 → エラーが出る？
2. タイトルに `<b>太字</b>` や `<script>alert(1)</script>` を入れて登録 → **文字のまま表示される？**（Jinja の `{{ }}` が自動で **エスケープ** している ＝ XSS 対策）
3. 第3回の `/hello?name=<b>太字</b>` を開いてみよう。太字になってしまうのはなぜ？（`f'...{name}...'` はエスケープされない）

### 6. commit して push（5分）

```
git add .
git commit -m "登録と一覧を作った"
git push
```

### 見本のテスト

見本には、テスト用の一時的なデータベースを使うテストが7つあります（[test_app.py](finish/test_app.py)）。XSS とセッションのテストも入っています。

```
cd week12/finish
pytest -v
```

### 早く終わった人

- 更新（Update）と削除（Delete）を作る（第13回の内容）
- 見本の `?lang=en` は **セッション** で言語を覚えている。仕組みを `app.py` の `inject_messages` で読んでみる
- [finish/static/style.css](finish/static/style.css) を参考に見た目を整える

## 提出（manaba）

- 自分のアプリの登録画面と一覧画面のスクリーンショット
- GitHub のリポジトリの URL（今日の commit があること）
- 振り返り3行：次回までに作りたい機能

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `405 Method Not Allowed` | `methods=['GET', 'POST']` の書き忘れ |
| `400 Bad Request` | `request.form['title']` の名前と、`<input name="...">` の名前が違う。`.get()` を使うと止まらない |
| `sqlite3.OperationalError: table events has no column named ...` | 表の列を変えたのに古い `events.db` のまま。消して `py init_db.py` |
| `TemplateNotFound: base.html` | `templates` フォルダの中に置く |
| 登録するたびに同じものが2つ | POST のあとに `redirect` していない |
| `RuntimeError: The session is unavailable because no secret key was set` | `app.secret_key` を設定する（見本の `app.py` 参照。本番の鍵は GitHub に書かない） |
