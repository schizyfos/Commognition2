import json
import os
import re
import time
import urllib.request

SUBSTACK_URL = "https://" + "ivanbaltay271484" + ".substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"
CACHE_FILE = "tree_cache.json"
JINA_PREFIX = "https://" + "r.jina" + ".ai/"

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
        # Overíme, či má cache nový formát (url -> dict); ak má starý, začneme načisto
        if loaded and isinstance(next(iter(loaded.values())), dict) and "section" in next(iter(loaded.values())):
            cache = loaded
    except Exception:
        pass

# 2. Stiahnutie kompletného zoznamu všetkých článkov zo sitemap.xml cez neblokovanú proxy
all_urls = []
try:
    sitemap_text = fetch_via_jina(f"{SUBSTACK_URL}/sitemap.xml")
    found = re.findall(r"https://ivanbaltay271484\.substack\.com/p/[a-zA-Z0-9_-]+", sitemap_text)
    seen = set()
    for u in found:
        if u not in seen and u != ROOT_POST_URL:
            seen.add(u)
            all_urls.append(u)
    print(f"Nájdených článkov v sitemap.xml: {len(all_urls)}")
except Exception as e:
    print(f"Chyba sitemap: {e}")

# 3. Pre každý článok, ktorý ešte nemáme v pamäti, zistíme jeho skutočnú sekciu a presný nadpis
new_count = 0
for url in all_urls:
    if url in cache and cache[url].get("section") in ALLOWED_SECTIONS:
        continue

    try:
        md = fetch_via_jina(url)
        # Názov článku býva v prvom riadku "Title: ..." alebo "# Nadpis"
        title_match = re.search(r"^Title:\s*(.+)$", md, re.MULTILINE)
        if title_match:
            title = title_match.group(1).split("|")[0].strip()
        else:
            h1 = re.search(r"^#\s+(.+)$", md, re.MULTILINE)
            title = h1.group(1).strip() if h1 else url.split("/p/")[-1]

        # Sekcia je v hlavičke článku ako odkaz [Názov sekcie](.../s/...)
        detected_sec = None
        for sec in ALLOWED_SECTIONS:
            if re.search(rf"\[{re.escape(sec)}\]\([^)]*/s/", md):
                detected_sec = sec
                break

        if detected_sec:
            cache[url] = {"title": title, "section": detected_sec}
            new_count += 1
            print(f"[{new_count}] {detected_sec} -> {title}")
        else:
            # Články mimo 7 hlavných sekcií (napr. How to?, No section) uložíme ako None, aby sme ich znova nesťahovali
            cache[url] = {"title": title, "section": "OTHER"}

        # Ukladáme priebežne každých 15 článkov (ak by vypršal čas behu, ďalší beh plynulo nadviaže)
        if new_count % 15 == 0:
            with open(CACHE_FILE, "w", encoding="utf-8") as f:
                json.dump(cache, f, ensure_ascii=False, indent=2)

        time.sleep(0.4)
    except Exception as e:
        print(f"Chyba pri {url}: {e}")
        time.sleep(1)

with open(CACHE_FILE, "w", encoding="utf-8") as f:
    json.dump(cache, f, ensure_ascii=False, indent=2)

# 4. Zostavenie stromu s presnými číslami
tree = {sec: [] for sec in ALLOWED_SECTIONS}
for url in all_urls:
    info = cache.get(url)
    if info and info.get("section") in tree:
        tree[info["section"]].append((info["title"], url))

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

