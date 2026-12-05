# 第13回　Webアプリの構築・発展（教科書 3.3.5、10.3.4）

## 今日のゴール

自分のアプリに、次のどちらか（できれば両方）を足す。

- **A. 更新（Update）と削除（Delete）**：登録したデータを直す・消す
- **B. ログイン（認証）**：登録した本人だけが、自分のデータを直せるようにする

開始時点のコード：前回の自分のアプリ（題材が決まらなかった人は [week12/finish](../week12/finish)）
見本：[finish/](finish)（イベント出欠アプリにログイン・更新・削除を足したもの）

> 第14回は成果発表です。**今日の最後の10分は発表の準備**に使います。

## 演習（30分）

### A. 更新と削除（12分）

#### 更新：GET で今の値を入れた画面、POST で UPDATE

```python
@app.route('/events/<int:event_id>/edit', methods=['GET', 'POST'])
def edit_event(event_id):
    event = find_event(event_id)              # なければ 404
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        date = request.form.get('date', '').strip()
        if not title:
            return render_template('edit.html', event=event, error='タイトルを入力してください')
        with get_db() as con:
            con.execute('UPDATE events SET title = ?, date = ? WHERE id = ?',
                        (title, date, event_id))
        return redirect(url_for('event_detail', event_id=event_id))
    return render_template('edit.html', event=event)
```

`templates/edit.html` は登録画面（`new.html`）とほぼ同じ。`value="{{ event.title }}"` で今の値を入れておく。見本：[edit.html](finish/templates/edit.html)

#### 削除：データを変えるので **POST**

```python
@app.route('/events/<int:event_id>/delete', methods=['POST'])
def delete_event(event_id):
    find_event(event_id)
    with get_db() as con:
        con.execute('DELETE FROM answers WHERE event_id = ?', (event_id,))   # 関係するデータも
        con.execute('DELETE FROM events WHERE id = ?', (event_id,))
    return redirect(url_for('events'))
```

詳細ページに、削除のボタンをフォームで置く。

```html
<form method="post" action="{{ url_for('delete_event', event_id=event.id) }}"
      onsubmit="return confirm('削除します。よろしいですか？');">
  <button>削除</button>
</form>
```

> 削除をリンク（GET）にすると、検索エンジンやブラウザの先読みが勝手に消してしまうことがあります。

### B. ログイン（15分）

見本の [auth.py](finish/auth.py) をコピーして使ってかまいません。中身を読んで、何をしているか説明できるようにしよう。

1. `db.py` の SCHEMA に **users の表** を足し、`events` に **owner_id** の列を足す（古い `events.db` は消して `py init_db.py`）

```sql
CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY,
    username      TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);
```

2. **パスワードはそのまま保存しない**。ハッシュ値（元に戻せない値）にする

```python
from werkzeug.security import generate_password_hash, check_password_hash

generate_password_hash('password123')     # 保存するとき
check_password_hash(保存した値, 入力された値)  # ログインのとき → True / False
```

3. ログインに成功したら **セッション** に利用者の id を覚える

```python
session['user_id'] = user_id
```

4. ログインが必要なページに `@login_required` を付ける（[auth.py](finish/auth.py) のデコレータ）

```python
@app.route('/events/new', methods=['GET', 'POST'])
@login_required
def new_event():
    ...
```

5. 更新・削除では **本人かどうか** を確かめ、違えば 403（禁止）

```python
if event['owner_id'] != g.user['id']:
    abort(403)
```

**認証**（あなたは誰？）と **認可**（あなたはこれをしてよい？）は別のもの。両方必要です。

ルートとテンプレートは見本を参考に：[app.py](finish/app.py)、[login.html](finish/templates/login.html)、[register.html](finish/templates/register.html)、[base.html](finish/templates/base.html)

### 動作の確認（3分）

- ログインしていないと、登録画面に行けない？
- 2人分の利用者を作り、**他の人のイベントの編集画面** の URL を直接開くと 403 になる？
- 見本のテスト：`cd week13/finish` → `pytest -v`（12件）

### commit して push

```
git add .
git commit -m "更新・削除とログインを作った"
git push
```

## 発表の準備（10分）

第14回は、**1人2分** でアプリを見せます（グループの中で順番に発表）。今日のうちに次を決めておこう。

1. 誰の、どんな困りごとを解決するアプリか（ペルソナ）……20秒
2. 実際に動かして見せる（一番見せたい機能を1つ）……60秒
3. 工夫したこと、苦労したこと（教科書の言葉を1つ使う。例：正規化、回帰テスト、コンフリクト）……30秒
4. まだできていないこと、次にやりたいこと……10秒

[week14 の手順書](../week14/README.md) の「発表メモ」に書いておくと楽です。

## 提出（manaba）

- 更新・削除・ログインのどれかが動いている画面のスクリーンショット
- GitHub のリポジトリの URL（今日の commit があること）
- 振り返り3行：認証と認可の違いを、自分のアプリの例で

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `no such column: owner_id` | 表を変えたのに古い `events.db` のまま。消して `py init_db.py` |
| `UNIQUE constraint failed: users.username` | 同じ名前の利用者がもういる（見本は先にチェックしている） |
| ログインしても、すぐログアウトされる | `app.secret_key` を設定していない、または起動のたびに変わっている |
| `AttributeError: '_AppCtxGlobals' object has no attribute 'user'` | `app.before_request(load_user)` を書き忘れ |
| 削除ボタンを押すと `405 Method Not Allowed` | フォームに `method="post"` がない |
| `werkzeug.routing.BuildError` | `url_for('...')` の名前は **関数の名前** |

## 先生のデモ：公開と運用

授業では、見本アプリを学外のサーバーに **デプロイ**（公開）する様子を見せます。

- 開発用の `flask run` ではなく、本番用のサーバー（gunicorn）で動かす
- 秘密の鍵（`SECRET_KEY`）は環境変数で渡し、GitHub には書かない
- HTTPS（通信の暗号化）
- コンテナ（Docker）で、どのサーバーでも同じ環境を作る（第5回の仮想環境の発展）

### 発展課題（任意・加点対象）：自分のアプリを公開する

自分のアプリもインターネットに公開してみたい人は、[発展課題の手順書](../extra/publish/README.md) を見てください（無料の PythonAnywhere を使います）。

**必須ではありません。やらなくても成績は下がりません。** 実施した人は、最終課題の評価で加点の対象にします。
