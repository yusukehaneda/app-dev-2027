"""ログイン（認証）の部品"""
import functools

from flask import g, redirect, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from db import get_db


def load_user():
    """セッションに覚えている user_id から、ログイン中の利用者を g.user に入れる"""
    user_id = session.get('user_id')
    g.user = None
    if user_id is not None:
        with get_db() as con:
            g.user = con.execute('SELECT id, username FROM users WHERE id = ?',
                                 (user_id,)).fetchone()


def login_required(view):
    """ログインしていなければ、ログイン画面へ移動させるデコレータ"""
    @functools.wraps(view)
    def wrapped(*args, **kwargs):
        if g.user is None:
            return redirect(url_for('login', next=request.path))
        return view(*args, **kwargs)
    return wrapped


def register_user(username, password):
    """利用者を登録する。成功なら None、失敗ならエラーメッセージを返す"""
    if not username or not password:
        return '名前とパスワードを入力してください'
    if len(password) < 8:
        return 'パスワードは8文字以上にしてください'
    with get_db() as con:
        if con.execute('SELECT 1 FROM users WHERE username = ?', (username,)).fetchone():
            return 'その名前はすでに使われています'
        # パスワードはそのまま保存せず、ハッシュ値（元に戻せない値）にして保存する
        con.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)',
                    (username, generate_password_hash(password)))
    return None


def check_login(username, password):
    """名前とパスワードが正しければ、その利用者の id を返す。違えば None"""
    with get_db() as con:
        user = con.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    if user is None or not check_password_hash(user['password_hash'], password):
        return None
    return user['id']
