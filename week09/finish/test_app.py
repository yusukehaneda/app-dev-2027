# test_app.py：pytest で実行する（先に python init_db.py で events.db を作っておく）
#   pytest -v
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
