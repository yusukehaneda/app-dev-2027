# イベント出欠アプリを動かすコンテナ（第13回：デプロイ）
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DB_PATH=/data/events.db

WORKDIR /app

# ライブラリを先に入れる（コードだけ変えたときに、ここを作り直さなくて済む）
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

COPY . .

# root ではない利用者で動かす。データベースは /data（ボリューム）に置く
RUN useradd --create-home appuser \
    && mkdir -p /data static \
    && chown -R appuser:appuser /data /app/static
USER appuser

EXPOSE 8000

# 表がなければ作ってから、本番用のサーバー（gunicorn）で起動する
CMD ["sh", "-c", "python init_db.py && exec gunicorn --workers 2 --bind 0.0.0.0:8000 app:app"]
