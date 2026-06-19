import urllib.request

def check_yt(vid):
    url = f"https://www.youtube.com/watch?v={vid}"
    oembed = f"https://www.youtube.com/oembed?url={url}&format=json"
    for name, u in [("watch", url), ("oembed", oembed)]:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=12) as r:
                print(vid, name, r.status)
        except Exception as e:
            print(vid, name, "FAIL", e)

def check_img(url):
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=12) as r:
            print("IMG", r.status, r.headers.get("Content-Type"), url[:70])
    except Exception as e:
        print("IMG FAIL", url[:70], e)

candidates = {
    "web_alt": "kUMe1FPcb0Y",
    "html": "pQN-pnXPaVg",
    "ml": "GwIo3YPzwAM",
    "uiux": "9BdtGjoQnIA",
    "video": "oT8K8Q26-HE",
    "cloud": "2LaAJq1lB1Q",
    "web_orig": "G3e-cpL7ofc",
}
print("YOUTUBE CANDIDATES")
for k, v in candidates.items():
    check_yt(v)

covers = {
    201: "https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=1280&h=720&fit=crop&auto=format&q=80",
    202: "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=1280&h=720&fit=crop&auto=format&q=80",
    203: "https://images.unsplash.com/photo-1507727990128-35aa804af6eb?w=1280&h=720&fit=crop&auto=format&q=80",
    204: "https://images.unsplash.com/photo-1627398242454-45a1465c2479?w=1280&h=720&fit=crop&auto=format&q=80",
    205: "https://images.unsplash.com/photo-1544383835-bda2bc66a55d?w=1280&h=720&fit=crop&auto=format&q=80",
    206: "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=1280&h=720&fit=crop&auto=format&q=80",
    207: "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?w=1280&h=720&fit=crop&auto=format&q=80",
    208: "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=1280&h=720&fit=crop&auto=format&q=80",
    209: "https://images.unsplash.com/photo-1555949963-aa79dcee981c?w=1280&h=720&fit=crop&auto=format&q=80",
    210: "https://images.unsplash.com/photo-1512941937669-90a1b58e7e9c?w=1280&h=720&fit=crop&auto=format&q=80",
    211: "https://images.unsplash.com/photo-1586717799252-134f0881c795?w=1280&h=720&fit=crop&auto=format&q=80",
    212: "https://images.unsplash.com/photo-1626785774573-4b799315345d?w=1280&h=720&fit=crop&auto=format&q=80",
    213: "https://images.unsplash.com/photo-1452587925148-ce544e77ee70?w=1280&h=720&fit=crop&auto=format&q=80",
    214: "https://images.unsplash.com/photo-1574717024653-61fd2cf4d44d?w=1280&h=720&fit=crop&auto=format&q=80",
    215: "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1280&h=720&fit=crop&auto=format&q=80",
}
print("\nCOVERS")
for cid, url in covers.items():
    check_img(url)
