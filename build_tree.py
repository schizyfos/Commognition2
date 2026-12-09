import csv
import json
import os
import re
import time
import urllib.parse
import urllib.request

SUBSTACK_URL = "https://" + "ivanbaltay271484" + ".substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"
CACHE_FILE = "tree_cache.json"
JINA_PREFIX = "https://" + "r.jina" + ".ai/"
RSS_PROXY = "https://" + "api.rss2json" + ".com/v1/api.json?rss_url="

ALLOWED_SECTIONS = [
    "Prepájanie",
    "Slovník",
    "Kalibrácia",
    "Naučiteľnosť",
    "Zovšeobecňovanie",
    "Testovanie",
    "Štruktúrovanie"
]

def fetch_via_jina(url):
    req = urllib.request.Request(
        JINA_PREFIX + url,
        headers={"User-Agent": "Mozilla/5.0", "X-Return-Format": "markdown"}
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read().decode("utf-8", errors="ignore")

# 1. Načítanie existujúcej pamäte (url -> {"title": ..., "section": ...})
cache = {}
if os.path.exists(CACHE_FILE):
    try:
        loaded = json.load(open(CACHE_FILE, "r", encoding="utf-8"))
        if loaded and isinstance(next(iter(loaded.values())), dict) and "section" in next(iter(loaded.values())):
            cache = loaded
    except Exception:
        pass

# 2. Zozbierame všetky články z posts.csv (história)
known_posts = {}
if os.path.exists("posts.csv"):
    with open("posts.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("is_published", "").lower() != "true":
                continue
            title = (row.get("title") or "").strip()
            raw_id = (row.get("post_id") or "").strip()
            slug = raw_id.split(".", 1)[-1] if "." in raw_id else raw_id
            if not title or not slug:
                continue
            url = f"{SUBSTACK_URL}/p/{slug}"
            if url != ROOT_POST_URL:
                known_posts[url] = title

# 3. Doplníme najnovšie články z hlavného RSS feedu (budúcnosť)
try:
    req = urllib.request.Request(RSS_PROXY + urllib.parse.quote(f"{SUBSTACK_URL}/feed"), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        if data.get("status") == "ok":
            for item in data.get("items", []):
                title = (item.get("title") or "").strip()
                link = (item.get("link") or "").strip().split("?")[0]
                if title and link and link != ROOT_POST_URL:
                    known_posts[link] = title
except Exception as e:
    print("RSS info:", e)

# Zahrnieme aj všetko, čo už bolo v cache
for url, info in cache.items():
    if url not in known_posts and url != ROOT_POST_URL:
        known_posts[url] = info.get("title", "")

print(f"Celkovo článkov na spracovanie: {len(known_posts)}")

# 4. Pre každý článok, ktorý ešte nemá zistenú skutočnú sekciu, ju prečítame zo stránky článku
checked = 0
for url, csv_title in known_posts.items():
    if url in cache and cache[url].get("section") in ALLOWED_SECTIONS + ["OTHER"]:
        continue

    try:
        md = fetch_via_jina(url)
        detected_sec = None
        for sec in ALLOWED_SECTIONS:
            # Sekcia je na stránke článku ako odkaz [Názov sekcie](.../s/...) alebo text nad nadpisom
            if re.search(rf"\[{re.escape(sec)}\]\([^)]*/s/", md) or re.search(rf"(^|\n)\s*{re.escape(sec)}\s*(\n|$)", md[:1500]):
                detected_sec = sec
                break

        cache[url] = {
            "title": csv_title,
            "section": detected_sec if detected_sec else "OTHER"
        }
        checked += 1
        print(f"[{checked}] {cache[url]['section']} -> {csv_title}")

        if checked % 15 == 0:
            with open(CACHE_FILE, "w", encoding="utf-8") as f:
                json.dump(cache, f, ensure_ascii=False, indent=2)

        time.sleep(0.35)
    except Exception as e:
        print(f"Chyba pri {url}: {e}")
        time.sleep(1)

with open(CACHE_FILE, "w", encoding="utf-8") as f:
    json.dump(cache, f, ensure_ascii=False, indent=2)

# 5. Zostavenie stromu s presnými číslami
tree = {sec: [] for sec in ALLOWED_SECTIONS}
for url, title in known_posts.items():
    info = cache.get(url)
    if info and info.get("section") in tree:
        tree[info["section"]].append((info.get("title") or title, url))

lines = [f"# [Commognition]({ROOT_POST_URL})", ""]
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

