import json
import os
import re
import urllib.request
from collections import defaultdict

SUBSTACK_URL = "https://ivanbaltay271484.substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"
CACHE_FILE = "substack_cache.json"

ALLOWED_SECTIONS = [
    "Prepájanie",
    "Slovník",
    "Kalibrácia",
    "Naučiteľnosť",
    "Zovšeobecňovanie",
    "Testovanie",
    "Štruktúrovanie"
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "application/json, text/html;q=0.9,*/*;q=0.8",
    "Referer": SUBSTACK_URL
}

def fetch_text(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8", errors="ignore")

# 1. Zistenie mapy section_id -> názov sekcie priamo z preloaded dát na Substacku
section_id_to_name = {}
try:
    html = fetch_text(SUBSTACK_URL)
    match = re.search(r'window\._preloads\s*=\s*JSON\.parse\("(.+?)"\);', html)
    if match:
        raw_json = bytes(match.group(1), "utf-8").decode("unicode_escape")
        preloads = json.loads(raw_json)
        pub = preloads.get("pub") or preloads.get("publication") or {}
        for sec in pub.get("sections", []):
            sid = sec.get("id")
            sname = (sec.get("name") or "").strip()
            if sid and sname in ALLOWED_SECTIONS:
                section_id_to_name[sid] = sname
except Exception as e:
    print(f"Upozornenie pri čítaní preloads: {e}")

# 2. Stiahnutie kompletného archívu cez verejné Substack API (po 50 článkoch až do konca)
all_posts = []
offset = 0
limit = 50
api_ok = False

while True:
    api_url = f"{SUBSTACK_URL}/api/v1/archive?sort=new&search=&offset={offset}&limit={limit}"
    try:
        data = json.loads(fetch_text(api_url))
        if not isinstance(data, list) or len(data) == 0:
            break
        api_ok = True
        all_posts.extend(data)
        if len(data) < limit:
            break
        offset += limit
    except Exception as e:
        print(f"API prerušené na offset={offset}: {e}")
        break

# Ak API prebehlo úspešne, uložíme aktuálny stav do cache.json
if api_ok and all_posts:
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump({"sections": section_id_to_name, "posts": all_posts}, f, ensure_ascii=False, indent=2)
elif os.path.exists(CACHE_FILE):
    with open(CACHE_FILE, "r", encoding="utf-8") as f:
        cached = json.load(f)
        section_id_to_name = {int(k): v for k, v in cached.get("sections", {}).items()}
        all_posts = cached.get("posts", [])

# 3. Roztriedenie článkov do 7 povolených sekcií
tree = {sec: [] for sec in ALLOWED_SECTIONS}

for post in all_posts:
    title = (post.get("title") or "").strip()
    slug = (post.get("slug") or "").strip()
    if not title or not slug:
        continue
    url = f"{SUBSTACK_URL}/p/{slug}"
    if url == ROOT_POST_URL:
        continue

    sid = post.get("section_id")
    sec_name = section_id_to_name.get(sid)
    if not sec_name:
        sec_obj = post.get("section") or {}
        sec_name = (sec_obj.get("name") or "").strip()

    if sec_name in tree:
        tree[sec_name].append((title, url))

# 4. Zápis čistého 2-úrovňového stromu do README.md
lines = [
    f"# [Commognition — Readme (Root)]({ROOT_POST_URL})",
    ""
]

for sec_name in ALLOWED_SECTIONS:
    items = tree[sec_name]
    if not items:
        continue
    lines.append(f"## {sec_name} ({len(items)})")
    for title, url in items:
        lines.append(f"- [{title}]({url})")
    lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

