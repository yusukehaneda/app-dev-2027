# デプロイ手順（教員用）：Ubuntu サーバーに Docker Compose で公開する

イベント出欠アプリの見本（[week12/finish](../week12/finish)）を、Ubuntu のサーバー（例：IDCF クラウドの VM）で公開する手順です。第13回の「公開と運用」のデモで使います。

## 構成

```
ブラウザ ──(80/443)──▶ Caddy（リバースプロキシ、HTTPS の証明書を自動取得）
                           │
                           ▼ (8000)
                       web（Flask アプリ＋gunicorn）
                           │
                           ▼
                       ボリューム app-data（SQLite の events.db）
```

| ファイル | 役割 |
|---|---|
| [week12/finish/Dockerfile](../week12/finish/Dockerfile) | アプリのコンテナの作り方（Python 3.13、gunicorn、root 以外の利用者で動かす） |
| [compose.yaml](compose.yaml) | web と Caddy の2つのコンテナをまとめて動かす |
| [Caddyfile](Caddyfile) | Caddy の設定（受けたアクセスを web に渡す） |
| [.env.example](.env.example) | 設定の見本。`.env` にコピーして使う（**`.env` は GitHub に上げない**） |

- 開発用の `flask run` ではなく、本番用のサーバー **gunicorn** で動かします。
- データベースは **ボリューム** に置くので、コンテナを作り直しても消えません。
- 起動のたびに `init_db.py` が動きますが、表やデータがあれば何もしません。

## 0. 前提

- Ubuntu 22.04 / 24.04 の VM に、Docker Engine と Docker Compose（`docker compose` コマンド）が入っている
- VM に SSH でログインでき、`docker` コマンドが使える（`sudo` が要るなら、以下のコマンドの頭に `sudo` を付ける）
- HTTPS で公開する場合：ドメイン名（例：`app.example.jp`）の DNS の A レコードを、VM のグローバル IP に向けてある

## 1. ポートを開ける（IDCF クラウドのコンソール）

IDCF クラウドでは、VM の外から届くようにするために、コンソールで次を設定します（画面の名前はサービスの版によって違うことがあります）。

| 設定 | 内容 |
|---|---|
| ファイアウォール | 80/TCP と 443/TCP を許可（SSH の 22/TCP は、自分の IP からだけにするのが安全） |
| ポートフォワード | グローバル IP の 80 → VM の 80、443 → VM の 443 |

VM の中で `ufw` を使っている場合は、VM の中でも開けます。

```
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
```

## 2. コードを取ってくる

```
git clone https://github.com/yusukehaneda/app-dev-2027.git
cd app-dev-2027/deploy
```

2回目以降（コードを更新したとき）は `git pull`。

## 3. 設定ファイル .env を作る

```
cp .env.example .env
python3 -c "import secrets; print(secrets.token_hex(32))"
nano .env
```

| 項目 | 書く値 |
|---|---|
| `SECRET_KEY` | 上のコマンドで出た長い文字列（セッションの秘密の鍵） |
| `SITE_ADDRESS` | ドメインがあるとき：`app.example.jp`（自動で HTTPS になる）<br>IP アドレスだけのとき：`:80`（HTTP のみ） |

## 4. 起動する

```
docker compose up -d --build
docker compose ps
```

`web` と `caddy` が `running` になれば OK。ブラウザで次を開く。

- ドメインあり：`https://app.example.jp/events`
- IP のみ：`http://<VM のグローバル IP>/events`

ドメインありの場合、最初のアクセスで Caddy が Let's Encrypt から証明書を取ります（数十秒かかることがあります）。

## 5. よく使う操作

| やりたいこと | コマンド |
|---|---|
| ログを見る | `docker compose logs -f web`（Caddy は `caddy`） |
| コードを更新して反映 | `git pull` → `docker compose up -d --build` |
| 止める（データは残る） | `docker compose down` |
| データも含めて全部消す | `docker compose down -v`（**データベースが消える**） |
| データベースをバックアップ | `docker compose cp web:/data/events.db ./events-backup.db` |
| コンテナの中に入る | `docker compose exec web sh` |

## 6. 授業でのデモの流れ（第13回、10分程度）

1. 学生の前で、手元の PC で直したコードを `git push`
2. サーバーで `git pull` → `docker compose up -d --build`
3. 学生がスマホで URL（または `/qr` の QR コード）を開き、出欠を回答する
4. `docker compose logs -f web` で、アクセスのログが流れるのを見せる
5. 話すこと：開発用サーバーと本番用サーバーの違い、秘密の鍵を GitHub に置かない理由、HTTPS、バックアップ

## 7. 注意

- **見本アプリにはログインがない**ので、URL を知っている人は誰でも登録・回答できます。授業のデモの間だけ公開し、終わったら `docker compose down` で止めることをおすすめします。
- 学生の個人情報（本名など）は入力させないように案内する（ニックネームで回答）。
- `SECRET_KEY` を変えると、それまでのセッション（言語の選択など）は無効になります。データは消えません。

## うまくいかないとき

| 症状 | 確かめること |
|---|---|
| ブラウザで開けない | IDCF のファイアウォールとポートフォワード、VM の ufw。VM の中で `curl -I http://localhost/events` が 200 なら、外側の設定の問題 |
| HTTPS の証明書が取れない | DNS が VM の IP を向いているか（`dig app.example.jp`）。80 番が外から開いているか（証明書の取得に必要）。`docker compose logs caddy` |
| `502 Bad Gateway` | web が起動していない。`docker compose logs web` |
| データが消えた | `docker compose down -v` をしていないか（`-v` はボリュームも消す） |
