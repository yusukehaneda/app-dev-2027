# 第5回　プログラム部品の利用（教科書 第6章）

## 今日のゴール

- 同じことを書いている所を **関数に括り出す**（リファクタリング）
- **pip** で他の人が作った部品（ライブラリ）を入れて、イベントの **QRコード** を作る
- `requirements.txt` で、使っているライブラリを記録する

開始時点のコード：[week04/finish](../week04/finish)

## 演習（30分）

### 1. DB 接続を get_db() に括り出す（8分）

`app.py` の `import` の下に、関数を足す。

```python
def get_db():
    """データベースにつなぐ（共通部分を括り出した）"""
    con = sqlite3.connect('events.db')
    con.row_factory = sqlite3.Row
    return con
```

`/events` を書きかえる。

```python
@app.route('/events')
def events():
    with get_db() as con:
        rows = con.execute('SELECT * FROM events').fetchall()
    return render_template('events.html', events=rows)
```

`flask run` して、**前と同じように動く** ことを確かめる。動きを変えずに書き直すこと＝リファクタリング。

### 2. 依存関係を見る（5分）

```
pip show flask
```

`Requires:` の行を見よう。Flask は6つのライブラリに **依存** していて、第2回の `pip install flask` で全部まとめて入っていました。

```
pip freeze > requirements.txt
```

できた `requirements.txt` を開いてみよう。これがあれば、別のPCで `pip install -r requirements.txt` するだけで同じ環境を作れます。

### 3. QRコードを作る（12分）

```
pip install "qrcode[pil]"
```

`app.py` の先頭に `import qrcode` を足し、最後にルートを足す。

```python
@app.route('/qr')
def qr():
    # イベント一覧のURLをQRコードの画像にして static フォルダに保存する
    qrcode.make(request.host_url + 'events').save('static/qr.png')
    return '<img src="/static/qr.png">'
```

`app.py` と同じ場所に **`static` フォルダを作ってから**、http://127.0.0.1:5000/qr を開く。

もう一度 `pip freeze > requirements.txt` して、qrcode が増えたことを確かめる。

### 4. スマホで読んでみる（5分）

スマホのカメラでQRコードを読む。`http://127.0.0.1:5000/events` と表示されれば OK。

> スマホで開いても表示されないのは正常です。127.0.0.1 は「自分自身」という意味なので、スマホにとってはスマホ自身を指します。

### 早く終わった人

- `requirements.txt` を隣の人と比べる。違いはある？
- `pip show qrcode` で、qrcode が何に依存しているか見る

## 提出（manaba）

- `/qr` の画面のスクリーンショット
- `requirements.txt` の中身
- 振り返り3行：`get_db()` に括り出して、何がよくなったか

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `ModuleNotFoundError: No module named 'qrcode'` | `(.venv)` を activate せずに pip install した。activate してからもう一度 |
| `FileNotFoundError: ... static/qr.png` | `static` フォルダを作っていない |
| `pip install qrcode[pil]` でエラー（Mac・zsh） | `"qrcode[pil]"` のように `"` で囲む |
| 画像が古いまま | ブラウザのキャッシュ。Ctrl + F5（Mac は Cmd + Shift + R） |

完成コード：[finish/](finish)
