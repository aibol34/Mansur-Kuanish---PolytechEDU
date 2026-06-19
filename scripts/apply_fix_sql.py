import sqlite3
from pathlib import Path

db = Path(__file__).resolve().parent.parent / "database" / "database.db"
sql = Path(__file__).resolve().parent.parent / "data" / "fix_demo_mp4_youtube.sql"
conn = sqlite3.connect(db)
conn.executescript(sql.read_text(encoding="utf-8"))
conn.commit()
n = conn.execute(
    "SELECT COUNT(*) FROM lessons WHERE video_file LIKE '%demo%.mp4%'"
).fetchone()[0]
print("remaining demo mp4:", n)
rows = conn.execute(
    "SELECT id, youtube_url, video_file FROM lessons WHERE id BETWEEN 1005 AND 1089 "
    "AND id IN (1005,1011,1017,1023,1029,1035,1041,1047,1053,1059,1065,1070,1076,1083,1089)"
).fetchall()
for r in rows:
    print(r)
conn.close()
