import csv
import json
import os
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

SUBSTACK_URL = "https://" + "ivanbaltay271484" + ".substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"
CACHE_FILE = "tree_cache.json"
CSV_FILE = "posts.csv"
RSS_PROXY = "https://" + "api.rss2json" + ".com/v1/api.json?rss_url="
ALLORIGINS_RAW = "https://" + "api.allorigins.win/raw?url="

ALLOWED_SECTIONS = [
    "Prepájanie",
    "Slovník",
    "Kalibrácia",
    "Naučiteľnosť",
    "Zovšeobecňovanie",
    "Testovanie",
    "Štruktúrovanie"
]

CHUNK_SIZE = 10

def guess_section(title, extra_text=""):
    full = (title + " " + extra_text).lower()
    for sec in ALLOWED_SECTIONS:
        if f"sekcia: {sec.lower()}" in full or f"sekcie {sec.lower()}" in full:
            return sec
    t_low = title.lower()
    if "slovník" in t_low or "ujasňovanie" in t_low or "pojm" in t_low:
        return "Slovník"
    if "kalibr" in t_low or "limita" in t_low or "chyba" in t_low:
        return "Kalibrácia"
    if "test" in t_low or "hra" in t_low or "pomôcka" in t_low:
        return "Testovanie"
    if "štruktúr" in t_low or "mapa" in t_low or "validác" in t_low:
        return "Štruktúrovanie"
    if "zovšeobecn" in t_low:
        return "Zovšeobecňovanie"
    if "prepáj" in t_low or "poézia" in t_low:
        return "Prepájanie"
    return "Naučiteľnosť"

cache = {}
if os.path.exists(CACHE_FILE):
    with open(CACHE_FILE, "r", encoding="utf-8") as f:
        cache = json.load(f)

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

ts = int(time.time())
fetched = False

# 1. Pokus: Substack JSON API cez AllOrigins proxy (vracia presný section_name bez 403)
try:
    target_api = urllib.parse.quote(f"{SUBSTACK_URL}/api/v1/posts?limit=25&_={ts}", safe="")
    req = urllib.request.Request(
        f"{ALLORIGINS_RAW}{target_api}",
        headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        posts = json.loads(resp.read().decode("utf-8"))
        if isinstance(posts, list) and len(posts) > 0:
            fetched = True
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
                if sec not in ALLOWED_SECTIONS:
                    sec = guess_section(title, p.get("subtitle") or "")
                cache[url] = {"title": title, "section": sec, "date": pub_date}
            print("AllOrigins API OK, stiahnutých príspevkov:", len(posts))
except Exception as e:
    print("AllOrigins API fallback:", e)

# 2. Pokus: Čerstvý XML RSS feed cez AllOrigins proxy (bez cache rss2json)
if not fetched:
    try:
        target_feed = urllib.parse.quote(f"{SUBSTACK_URL}/feed?t={ts}", safe="")
        req = urllib.request.Request(
            f"{ALLORIGINS_RAW}{target_feed}",
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            root = ET.fromstring(resp.read())
            items = root.findall(".//item")
            if items:
                fetched = True
                for item in items:
                    title = (item.findtext("title") or "").strip()
                    link = (item.findtext("link") or "").strip().split("?")[0]
                    pub_date = (item.findtext("pubDate") or "").strip()
                    desc = (item.findtext("description") or "").strip()
                    if not title or not link or link == ROOT_POST_URL:
                        continue
                    if link not in cache or cache[link].get("title") == "Commognition":
                        sec = cache.get(link, {}).get("section")
                        if sec not in ALLOWED_SECTIONS:
                            sec = guess_section(title, desc[:500])
                        cache[link] = {"title": title, "section": sec, "date": pub_date}
                print("AllOrigins XML RSS OK, položiek:", len(items))
    except Exception as e:
        print("AllOrigins XML RSS fallback:", e)

# 3. Pokus: Záložný rss2json proxy
if not fetched:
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
                    desc = (item.get("description") or "").strip()
                    if not title or not link or link == ROOT_POST_URL:
                        continue
                    if link not in cache or cache[link].get("title") == "Commognition":
                        sec = cache.get(link, {}).get("section")
                        if sec not in ALLOWED_SECTIONS:
                            sec = guess_section(title, desc[:500])
                        cache[link] = {"title": title, "section": sec, "date": pub_date}
    except Exception as e:
        print("RSS proxy info:", e)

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
    for title, url in items[:CHUNK_SIZE]:
        lines.append(f"- [{title}]({url})")
    for i in range(CHUNK_SIZE, len(items), CHUNK_SIZE):
        chunk = items[i:i + CHUNK_SIZE]
        start_num = i + 1
        end_num = i + len(chunk)
        lines.append(f"- {start_num}–{end_num} <!-- markmap: fold -->")
        for title, url in chunk:
            lines.append(f"  - [{title}]({url})")
    lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
