import csv
import json
import os
import urllib.parse
import urllib.request

SUBSTACK_URL = "https://" + "ivanbaltay271484" + ".substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"
CACHE_FILE = "tree_cache.json"
CSV_FILE = "posts.csv"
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

CHUNK_SIZE = 12

cache = {}
if os.path.exists(CACHE_FILE):
    with open(CACHE_FILE, "r", encoding="utf-8") as f:
        cache = json.load(f)

# 1. Presné názvy a dátumy z posts.csv
date_map = {}
if os.path.exists(CSV_FILE):
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            raw_id = (row.get("post_id") or "").strip()
            slug = raw_id.split(".", 1)[1] if "." in raw_id else raw_id
            real_title = (row.get("title") or "").strip()
            post_date = (row.get("post_date") or "").strip()
            if not slug or not real_title:
                continue
            url = f"{SUBSTACK_URL}/p/{slug}"
            date_map[url] = post_date
            if url in cache:
                cache[url]["title"] = real_title
                if post_date:
                    cache[url]["date"] = post_date

# 2. Automatické načítanie nových článkov vrátane presnej sekcie cez Substack API
api_ok = False
try:
    req = urllib.request.Request(
        f"{SUBSTACK_URL}/api/v1/posts?limit=50",
        headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        posts = json.loads(resp.read().decode("utf-8"))
        if isinstance(posts, list) and len(posts) > 0:
            api_ok = True
            for p in posts:
                slug = (p.get("slug") or "").strip()
                title = (p.get("title") or "").strip()
                pub_date = (p.get("post_date") or "").strip()
                if not slug or not title:
                    continue
                url = f"{SUBSTACK_URL}/p/{slug}"
                if url == ROOT_POST_URL:
                    continue
                sec = (p.get("section_name") or "").strip()
                if sec not in ALLOWED_SECTIONS and url in cache:
                    sec = cache[url].get("section", "OTHER")
                if sec in ALLOWED_SECTIONS:
                    cache[url] = {"title": title, "section": sec, "date": pub_date}
except Exception as e:
    print("Substack API fallback na RSS:", e)

# 3. Záložný RSS feed
if not api_ok:
    try:
        req = urllib.request.Request(
            RSS_PROXY + urllib.parse.quote(f"{SUBSTACK_URL}/feed"),
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("status") == "ok":
                for item in data.get("items", []):
                    title = (item.get("title") or "").strip()
                    link = (item.get("link") or "").strip().split("?")[0]
                    pub_date = (item.get("pubDate") or "").strip()
                    if not title or not link or link == ROOT_POST_URL:
                        continue
                    if link not in cache or cache[link].get("title") == "Commognition":
                        t_low = title.lower()
                        sec = cache.get(link, {}).get("section", "Naučiteľnosť")
                        if sec not in ALLOWED_SECTIONS:
                            sec = "Naučiteľnosť"
                            if "slovník" in t_low or "ujasňovanie" in t_low or "pojm" in t_low:
                                sec = "Slovník"
                            elif "kalibr" in t_low or "limita" in t_low or "chyba" in t_low:
                                sec = "Kalibrácia"
                            elif "test" in t_low or "hra" in t_low or "pomôcka" in t_low:
                                sec = "Testovanie"
                            elif "štruktúr" in t_low or "mapa" in t_low:
                                sec = "Štruktúrovanie"
                            elif "zovšeobecn" in t_low:
                                sec = "Zovšeobecňovanie"
                            elif "prepáj" in t_low or "poézia" in t_low:
                                sec = "Prepájanie"
                        cache[link] = {"title": title, "section": sec, "date": pub_date}
    except Exception as e:
        print("RSS info:", e)

with open(CACHE_FILE, "w", encoding="utf-8") as f:
    json.dump(cache, f, ensure_ascii=False, indent=2)

sorted_items = sorted(
    cache.items(),
    key=lambda kv: kv[1].get("date") or date_map.get(kv[0], ""),
    reverse=True
)

tree = {sec: [] for sec in ALLOWED_SECTIONS}
for url, info in sorted_items:
    if url == ROOT_POST_URL:
        continue
    sec = info.get("section")
    if sec in tree:
        tree[sec].append((info.get("title", ""), url))

lines = [f"# [Commognition]({ROOT_POST_URL})", ""]
for sec_name in ALLOWED_SECTIONS:
    items = tree[sec_name]
    if not items:
        continue
    lines.append(f"## {sec_name} ({len(items)})")
    if len(items) <= 15:
        for title, url in items:
            lines.append(f"- [{title}]({url})")
    else:
        for i in range(0, len(items), CHUNK_SIZE):
            chunk = items[i:i + CHUNK_SIZE]
            start_num = i + 1
            end_num = i + len(chunk)
            label = "Najnovšie" if i == 0 else f"Články {start_num}–{end_num}"
            lines.append(f"### {label} ({start_num}–{end_num})")
            for title, url in chunk:
                lines.append(f"- [{title}]({url})")
    lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
import csv
import json
import os
import urllib.parse
import urllib.request

SUBSTACK_URL = "https://" + "ivanbaltay271484" + ".substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"
CACHE_FILE = "tree_cache.json"
CSV_FILE = "posts.csv"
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

CHUNK_SIZE = 12

cache = {}
if os.path.exists(CACHE_FILE):
    with open(CACHE_FILE, "r", encoding="utf-8") as f:
        cache = json.load(f)

# 1. Presné názvy a dátumy z posts.csv
date_map = {}
if os.path.exists(CSV_FILE):
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            raw_id = (row.get("post_id") or "").strip()
            slug = raw_id.split(".", 1)[1] if "." in raw_id else raw_id
            real_title = (row.get("title") or "").strip()
            post_date = (row.get("post_date") or "").strip()
            if not slug or not real_title:
                continue
            url = f"{SUBSTACK_URL}/p/{slug}"
            date_map[url] = post_date
            if url in cache:
                cache[url]["title"] = real_title
                if post_date:
                    cache[url]["date"] = post_date

# 2. Automatické načítanie nových článkov vrátane presnej sekcie cez Substack API
api_ok = False
try:
    req = urllib.request.Request(
        f"{SUBSTACK_URL}/api/v1/posts?limit=50",
        headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        posts = json.loads(resp.read().decode("utf-8"))
        if isinstance(posts, list) and len(posts) > 0:
            api_ok = True
            for p in posts:
                slug = (p.get("slug") or "").strip()
                title = (p.get("title") or "").strip()
                pub_date = (p.get("post_date") or "").strip()
                if not slug or not title:
                    continue
                url = f"{SUBSTACK_URL}/p/{slug}"
                if url == ROOT_POST_URL:
                    continue
                sec = (p.get("section_name") or "").strip()
                if sec not in ALLOWED_SECTIONS and url in cache:
                    sec = cache[url].get("section", "OTHER")
                if sec in ALLOWED_SECTIONS:
                    cache[url] = {"title": title, "section": sec, "date": pub_date}
except Exception as e:
    print("Substack API fallback na RSS:", e)

# 3. Záložný RSS feed
if not api_ok:
    try:
        req = urllib.request.Request(
            RSS_PROXY + urllib.parse.quote(f"{SUBSTACK_URL}/feed"),
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("status") == "ok":
                for item in data.get("items", []):
                    title = (item.get("title") or "").strip()
                    link = (item.get("link") or "").strip().split("?")[0]
                    pub_date = (item.get("pubDate") or "").strip()
                    if not title or not link or link == ROOT_POST_URL:
                        continue
                    if link not in cache or cache[link].get("title") == "Commognition":
                        t_low = title.lower()
                        sec = cache.get(link, {}).get("section", "Naučiteľnosť")
                        if sec not in ALLOWED_SECTIONS:
                            sec = "Naučiteľnosť"
                            if "slovník" in t_low or "ujasňovanie" in t_low or "pojm" in t_low:
                                sec = "Slovník"
                            elif "kalibr" in t_low or "limita" in t_low or "chyba" in t_low:
                                sec = "Kalibrácia"
                            elif "test" in t_low or "hra" in t_low or "pomôcka" in t_low:
                                sec = "Testovanie"
                            elif "štruktúr" in t_low or "mapa" in t_low:
                                sec = "Štruktúrovanie"
                            elif "zovšeobecn" in t_low:
                                sec = "Zovšeobecňovanie"
                            elif "prepáj" in t_low or "poézia" in t_low:
                                sec = "Prepájanie"
                        cache[link] = {"title": title, "section": sec, "date": pub_date}
    except Exception as e:
        print("RSS info:", e)

with open(CACHE_FILE, "w", encoding="utf-8") as f:
    json.dump(cache, f, ensure_ascii=False, indent=2)

sorted_items = sorted(
    cache.items(),
    key=lambda kv: kv[1].get("date") or date_map.get(kv[0], ""),
    reverse=True
)

tree = {sec: [] for sec in ALLOWED_SECTIONS}
for url, info in sorted_items:
    if url == ROOT_POST_URL:
        continue
    sec = info.get("section")
    if sec in tree:
        tree[sec].append((info.get("title", ""), url))

lines = [f"# [Commognition]({ROOT_POST_URL})", ""]
for sec_name in ALLOWED_SECTIONS:
    items = tree[sec_name]
    if not items:
        continue
    lines.append(f"## {sec_name} ({len(items)})")
    if len(items) <= 15:
        for title, url in items:
            lines.append(f"- [{title}]({url})")
    else:
        for i in range(0, len(items), CHUNK_SIZE):
            chunk = items[i:i + CHUNK_SIZE]
            start_num = i + 1
            end_num = i + len(chunk)
            label = "Najnovšie" if i == 0 else f"Články {start_num}–{end_num}"
            lines.append(f"### {label} ({start_num}–{end_num})")
            for title, url in chunk:
                lines.append(f"- [{title}]({url})")
    lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

