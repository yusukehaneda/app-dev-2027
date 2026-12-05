"""app.py のテスト：pytest -v
テスト用の一時的なデータベースを使うので、events.db は変わらない
"""
import pytest

import db
from app import app


@pytest.fixture
def client(tmp_path):
    """テストごとに空のデータベースを用意する"""
    db.DB_NAME = str(tmp_path / 'test.db')
    db.init_db()
    with db.get_db() as con:
        con.execute("INSERT INTO events (title, date) VALUES ('テスト', '2027-12-10')")
    return app.test_client()


def test_events_page(client):
    """一覧が表示される"""
    res = client.get('/events')
    assert res.status_code == 200
    assert 'テスト' in res.get_data(as_text=True)


def test_not_found(client):
    """ないイベントは 404"""
    assert client.get('/events/999').status_code == 404


def test_empty_title(client):
    """タイトルが空ならエラーメッセージ"""
    res = client.post('/events/new', data={'title': '', 'date': '2027-12-10'})
    assert 'タイトルを入力してください' in res.get_data(as_text=True)


def test_create_and_redirect(client):
    """登録すると一覧へ移動し、一覧に出る"""
    res = client.post('/events/new', data={'title': '打ち上げ', 'date': '2027-12-20'})
    assert res.status_code == 302
    assert '打ち上げ' in client.get('/events').get_data(as_text=True)


def test_answer(client):
    """出欠を回答すると、詳細ページに出る"""
    client.post('/events/1/answer', data={'name': '佐藤', 'status': 'yes'})
    page = client.get('/events/1').get_data(as_text=True)
    assert '佐藤' in page


def test_xss_is_escaped(client):
    """タイトルの HTML タグは、そのまま文字として表示される（XSS対策）"""
    client.post('/events/new', data={'title': '<script>alert(1)</script>', 'date': ''})
    page = client.get('/events').get_data(as_text=True)
    assert '<script>alert(1)</script>' not in page
    assert '&lt;script&gt;' in page


def test_language_is_remembered(client):
    """?lang=en で英語にすると、次のページでも英語のまま（セッション）"""
    client.get('/events?lang=en')
    assert 'Events' in client.get('/events').get_data(as_text=True)
