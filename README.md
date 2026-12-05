# アプリケーション開発（2027年度 前期）演習リポジトリ

中央大学 国際情報学部「アプリケーション開発」の演習の手順書とサンプルコードです。
教科書：飯尾淳『アプリケーション開発の基礎』（近代科学社）

授業では、ゼミやサークルの **「イベント出欠アプリ」** を Python と Flask で少しずつ育てていきます。

## 使い方

- 各回のフォルダの `README.md` が、その回の **手順書** です。ブラウザで開いたまま演習を進めてください。
- 各回の `finish/` フォルダが、その回の **完成コード** です。
- **遅れたとき・休んだとき**：前の回の `finish/` をコピーすれば、その回の開始時点から始められます。
- コードのダウンロード：このページ上の緑の「Code」ボタン →「Download ZIP」。

## 各回の手順書

| 回 | テーマ | 教科書 | 手順書 | 開始時点のコード |
|---|---|---|---|---|
| 事前 | 開発環境の準備（第2回までに） | 2章 | [setup](setup/README.md) | ― |
| 1 | アプリの種類 | 1章 | [week01](week01/README.md) | ― |
| 2 | 開発環境とツール | 2章 | [week02](week02/README.md) | ― |
| 3 | ユーザインタフェース | 3章 | [week03](week03/README.md) | [week02/finish](week02/finish) |
| 4 | データの保存 | 4章 | [week04](week04/README.md) | [week03/finish](week03/finish) |
| 5 | ライブラリの利用 | 6章 | [week05](week05/README.md) | [week04/finish](week04/finish) |
| 6 | 大規模なプログラム | 5章 | [week06](week06/README.md) | [week05/finish](week05/finish) |
| 7 | 開発工程 | 7章 | [week07](week07/README.md) | ― |
| 8 | デバッグと最適化 | 8章 | [week08](week08/README.md) | [week08/bughunt](week08/bughunt) |
| 9 | エラー処理とテスト | 9章 | [week09](week09/README.md) | [week06/finish](week06/finish) |
| 10 | チームでの開発 | 10章 | [week10](week10/README.md) | [week09/finish](week09/finish) |
| 11 | オープンソースソフトウェア | 11章 | [week11](week11/README.md) | [week10/finish](week10/finish) |
| 12 | Webアプリの構築（基礎） | 3.3、7.4 | [week12](week12/README.md) | [week11/finish](week11/finish) |
| 13 | Webアプリの構築（発展） | 3.3.5、10.3.4 | [week13](week13/README.md) | [week12/finish](week12/finish) |
| 14 | 総括・成果発表 | 全体 | [week14](week14/README.md) | ― |
| 発展 | 自分のアプリを公開する（**任意・加点対象**） | 10.3.4 | [extra/publish](extra/publish/README.md) | 自分のアプリ |

## 困ったときは

1. エラーメッセージを **一番下の行から** 読む（英語でも、機械翻訳を使ってでも）。
2. 各回の手順書の最後にある「よくあるエラー」を見る。
3. 隣の人に聞く。
4. それでもだめなら、エラー画面のスクリーンショットと「試したこと」を manaba で質問する。

## ライセンス

- **プログラムのコード**（`.py`、`.html`、`.css` など）：[MIT License](LICENSE)
- **手順書**（`README.md` など Markdown の文書）：[CC BY 4.0](LICENSE-docs.md)

`week11/finish/LICENSE` は、第11回の演習で自分のリポジトリに付けるライセンスの **見本** です（名前の部分を自分の名前にして使う）。

教科書（飯尾淳『アプリケーション開発の基礎』）の内容そのものは、このリポジトリには含まれていません。教科書の図や本文は、教科書で確認してください。
