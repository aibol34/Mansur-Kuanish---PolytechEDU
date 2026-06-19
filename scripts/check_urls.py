import sqlite3
import urllib.request

conn = sqlite3.connect("database/database.db")
courses = conn.execute(
    "SELECT id, title, cover_image FROM courses WHERE id BETWEEN 201 AND 215 ORDER BY id"
).fetchall()
print("COURSES")
for r in courses:
    print(r)

rows = conn.execute(
    "SELECT id, course_id, title, youtube_url FROM lessons "
    "WHERE id BETWEEN 1001 AND 1090 AND youtube_url IS NOT NULL AND trim(youtube_url) != '' "
    "ORDER BY id"
).fetchall()
print("\nYOUTUBE LESSONS", len(rows))
for r in rows:
    print(r)

print("\nCHECK YOUTUBE oembed")
for lid, cid, title, url in rows:
    vid = url.split("v=")[-1].split("&")[0] if "v=" in url else url.rsplit("/", 1)[-1]
    oembed = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json"
    try:
        with urllib.request.urlopen(oembed, timeout=10) as resp:
            ok = resp.status == 200
    except Exception as e:
        ok = False
        err = str(e)[:80]
    else:
        err = "OK"
    print(f"{lid} {vid} {ok} {err}")

conn.close()
