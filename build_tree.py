import json
import os
import urllib.parse
import urllib.request

SUBSTACK_URL = "https://" + "ivanbaltay271484" + ".substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"
CACHE_FILE = "tree_cache.json"

SECTIONS = [
    ("Prepájanie", "prepajanie"),
    ("Slovník", "slovnik"),
    ("Kalibrácia", "kalibracia"),
    ("Naučiteľnosť", "naucitelnost"),
    ("Zovšeobecňovanie", "zovseobecnovanie"),
    ("Testovanie", "testovanie"),
    ("Štruktúrovanie", "strukturovanie")
]

# Načítame doteraz uložené články (aby sa staršie nikdy nestratili)
cache = {name: {} for name, _ in SECTIONS}
if os.path.exists(CACHE_FILE):
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            loaded = json.load(f)
            for name, _ in SECTIONS:
                cache[name] = loaded.get(name, {})
    except Exception:
        pass

for sec_name, slug in SECTIONS:
    rss_url = f"{SUBSTACK_URL}/s/{slug}/feed"
    proxy_url = f"https://rss2json.com{urllib.parse.quote(rss_url)}&count=50"
    try:
        req = urllib.request.Request(proxy_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("status") == "ok":
                for item in data.get("items", []):
                    title = (item.get("title") or "").strip()
                    link = (item.get("link") or "").strip().split("?")[0]
                    if title and link and link != ROOT_POST_URL:
                        cache[sec_name][link] = title
        print(f"{sec_name}: celkovo {len(cache[sec_name])} článkov")
    except Exception as e:
        print(f"{sec_name}: chyba {e}")

# Uložíme aktualizovanú pamäť späť do repozitára
with open(CACHE_FILE, "w", encoding="utf-8") as f:
    json.dump(cache, f, ensure_ascii=False, indent=2)

lines = [
    f"# [Commognition — Readme (Root)]({ROOT_POST_URL})",
    ""
]

for sec_name, _ in SECTIONS:
    items = cache[sec_name]
    if not items:
        continue
    lines.append(f"## {sec_name} ({len(items)})")
    for link, title in items.items():
        lines.append(f"- [{title}]({link})")
    lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
