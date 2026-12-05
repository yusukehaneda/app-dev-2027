import json

events = [
    {'title': 'ゼミ合宿の説明会', 'date': '12/10'},
    {'title': 'サークル新歓ミーティング', 'date': '12/15'},
]

# 書き込み（w は上書き）
with open('events.json', 'w', encoding='utf-8') as f:
    json.dump(events, f, ensure_ascii=False, indent=2)

# 読み込み
with open('events.json', 'r', encoding='utf-8') as f:
    loaded = json.load(f)

for e in loaded:
    print(e['date'], e['title'])
