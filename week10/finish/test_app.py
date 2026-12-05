"""app.py のテスト。先に python init_db.py を実行してから pytest -v"""
from app import app


def test_events_page():
    """一覧が表示される"""
    client = app.test_client()
    res = client.get('/events')
    assert res.status_code == 200


def test_not_found():
    """ないイベントは 404"""
    client = app.test_client()
    res = client.get('/events/999')
    assert res.status_code == 404


def test_empty_title():
    """タイトルが空なら、エラーメッセージを出す"""
    client = app.test_client()
    res = client.post('/add', data={'title': '', 'date': '12/10'})
    assert 'タイトルを入力してください' in res.get_data(as_text=True)
