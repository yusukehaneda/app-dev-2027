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


def signup_and_login(client, name='sato', password='password123'):
    """利用者を登録してログインする"""
    client.post('/register', data={'username': name, 'password': password})
    return client.post('/login', data={'username': name, 'password': password})


def test_events_page(client):
    """一覧が表示される"""
    res = client.get('/events')
    assert res.status_code == 200
    assert 'テスト' in res.get_data(as_text=True)


def test_not_found(client):
    """ないイベントは 404"""
    assert client.get('/events/999').status_code == 404


def test_new_requires_login(client):
    """ログインしていなければ、登録画面ではなくログイン画面へ"""
    res = client.get('/events/new')
    assert res.status_code == 302
    assert '/login' in res.headers['Location']


def test_password_is_hashed(client):
    """パスワードはそのまま保存しない"""
    signup_and_login(client)
    with db.get_db() as con:
        stored = con.execute("SELECT password_hash FROM users WHERE username = 'sato'").fetchone()[0]
    assert stored != 'password123'


def test_wrong_password(client):
    """パスワードが違えばログインできない"""
    client.post('/register', data={'username': 'sato', 'password': 'password123'})
    res = client.post('/login', data={'username': 'sato', 'password': 'wrong-pass'})
    assert '名前かパスワードが違います' in res.get_data(as_text=True)


def test_short_password(client):
    """短いパスワードは登録できない"""
    res = client.post('/register', data={'username': 'sato', 'password': 'abc'})
    assert '8文字以上' in res.get_data(as_text=True)


def test_empty_title(client):
    """タイトルが空ならエラーメッセージ"""
    signup_and_login(client)
    res = client.post('/events/new', data={'title': '', 'date': '2027-12-10'})
    assert 'タイトルを入力してください' in res.get_data(as_text=True)


def test_create_edit_delete(client):
    """ログインして、登録・更新・削除ができる"""
    signup_and_login(client)
    client.post('/events/new', data={'title': '打ち上げ', 'date': '2027-12-20'})
    with db.get_db() as con:
        event_id = con.execute("SELECT id FROM events WHERE title = '打ち上げ'").fetchone()[0]
    client.post(f'/events/{event_id}/edit', data={'title': '忘年会', 'date': '2027-12-20'})
    assert '忘年会' in client.get('/events').get_data(as_text=True)
    client.post(f'/events/{event_id}/delete')
    assert client.get(f'/events/{event_id}').status_code == 404


def test_cannot_edit_others_event(client):
    """他の人が登録したイベントは、編集も削除もできない（403）"""
    signup_and_login(client, 'sato')
    client.post('/events/new', data={'title': '佐藤のイベント', 'date': ''})
    client.post('/logout')
    signup_and_login(client, 'tanaka')
    assert client.get('/events/2/edit').status_code == 403
    assert client.post('/events/2/delete').status_code == 403


def test_answer_without_login(client):
    """出欠の回答はログインなしでできる"""
    client.post('/events/1/answer', data={'name': '佐藤', 'status': 'yes'})
    assert '佐藤' in client.get('/events/1').get_data(as_text=True)


def test_xss_is_escaped(client):
    """タイトルの HTML タグは、そのまま文字として表示される（XSS対策）"""
    signup_and_login(client)
    client.post('/events/new', data={'title': '<script>alert(1)</script>', 'date': ''})
    page = client.get('/events').get_data(as_text=True)
    assert '<script>alert(1)</script>' not in page
    assert '&lt;script&gt;' in page


def test_open_redirect_blocked(client):
    """ログイン後に外のサイトへは移動しない"""
    client.post('/register', data={'username': 'sato', 'password': 'password123'})
    res = client.post('/login?next=//evil.example.com',
                      data={'username': 'sato', 'password': 'password123'})
    assert 'evil.example.com' not in res.headers['Location']
