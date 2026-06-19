import urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0"}
videos = [
    ("1001 keep", "rfscVS0vtbw"),
    ("1007 web", "G3e-cpL7ofc"),
    ("1013 html", "qz0aDgRhTkI"),
    ("1049 ml", "ukzFI-9rQD8"),
    ("1061 uiux", "c9WgN0ZHTuk"),
    ("1081 video", "HlsjY-miFtI"),
    ("1085 cloud", "18ECWRtl2KA"),
]

for label, vid in videos:
    url = f"https://www.youtube.com/embed/{vid}"
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=12)
        body = r.read(200000).decode("utf-8", "ignore")
        if "Video unavailable" in body or "Playback on other websites has been disabled" in body:
            print(label, vid, "EMBED BLOCKED")
        else:
            print(label, vid, "EMBED OK", r.status)
    except Exception as exc:
        print(label, vid, "EMBED FAIL", exc)
