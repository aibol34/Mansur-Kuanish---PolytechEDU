import json
import urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0"}


def check(vid):
    watch = f"https://www.youtube.com/watch?v={vid}"
    oembed = f"https://www.youtube.com/oembed?url={watch}&format=json"
    try:
        html = urllib.request.urlopen(
            urllib.request.Request(watch, headers=HEADERS), timeout=12
        ).read(500000).decode("utf-8", "ignore")
        unavailable = "Video unavailable" in html
        w = "UNAV" if unavailable else "watch OK"
    except Exception as exc:
        w = f"watch FAIL {exc}"
    try:
        data = json.load(
            urllib.request.urlopen(urllib.request.Request(oembed, headers=HEADERS), timeout=10)
        )
        oe = f"oembed OK: {data['title'][:60]}"
    except Exception:
        oe = "oembed FAIL"
    print(vid, w, "|", oe)


print("CURRENT")
for v in ["qz0aDgRhTkI", "ukzFI-9rQD8", "c9WgN0ZHTuk", "HlsjY-miFtI", "18ECWRtl2KA", "G3e-cpL7ofc"]:
    check(v)

print("REPLACEMENTS")
for v in [
    "pQN-pnXPaVg",
    "2LaAJq1lB1Q",
    "_Hp_dI0DzY4",
    "7ArmBVF2dCs",
    "b9EkW9lXlH4",
    "3VJvE7LQJlY",
    "nlu16eyXpRw",
    "aO858HyDjJo",
    "4JaM02wNXsE",
]:
    check(v)
