import csv
import json
import os
import urllib.parse
import urllib.request

SUBSTACK_URL = "https://" + "ivanbaltay271484" + ".substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"
CACHE_FILE = "tree_cache.json"

ALLOWED_SECTIONS = [
    "Prepájanie",
    "Slovník",
    "Kalibrácia",
    "Naučiteľnosť",
    "Zovšeobecňovanie",
    "Testovanie",
    "Štruktúrovanie"
]

BRANCH_RULES = [
    ("Slovník", ["slovník", "definícia", "pojem", "význam", "jazyk", "terminológia", "metafora", "slovo", "pomenovanie"]),
    ("Kalibrácia", ["kalibrácia", "predikcia", "odhad", "pravdepodobnosť", "chyba", "omyl", "istota", "bayesian", "realistický", "miera", "presnosť"]),
    ("Testovanie", ["testovanie", "test", "hádanka", "experiment", "dôkaz", "falzifikácia", "overenie", "pokus", "simulácia", "úloha", "problém"]),
    ("Štruktúrovanie", ["štruktúr", "mapa", "bludisko", "toy pomôcka", "hranica", "zásah hranicou", "architektúra", "systém", "lešenie", "okraj", "vrstva"]),
    ("Zovšeobecňovanie", ["zovšeobecn", "abstrakcia", "fyzikálna poézia", "manifest", "princíp", "zákon", "teória", "univerzál", "efektívnej vyčísliteľnosti", "nestlačiteľnosť"]),
    ("Prepájanie", ["prepájanie", "prepojenie", "analógia", "kontext", "roj", "multiagent", "komunikácia", "dialóg", "commognition", "spĺňanie rényiho sna", "vzťah", "most"]),
]

def classify_post(title, subtitle=""):
    text = f"{title} {subtitle}".lower()
    for sec_name, keywords in BRANCH_RULES:
        if any(kw in text for kw in keywords):
            return sec_name
    return "Naučiteľnosť"

# 1. Načítanie trvalej pamäte (všetky doteraz objavené články)
cache = {name: {} for name in ALLOWED_SECTIONS}
if os.path.exists(CACHE_FILE):
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            loaded = json.load(f)
            for name in ALLOWED_SECTIONS:
                cache[name] = loaded.get(name, {})
    except Exception:
        pass

# 2. Ak je pamäť prázdna a v repozitári je posts.csv, naplníme ju ako východiskový bod
if sum(len(v) for v in cache.values()) == 0 and os.path.exists("posts.csv"):
    with open("posts.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("is_published", "").lower() != "true":
                continue
            title = (row.get("title") or "").strip()
            subtitle = (row.get("subtitle") or "").strip()
            raw_id = (row.get("post_id") or "").strip()
            slug = raw_id.split(".", 1)[-1] if "." in raw_id else raw_id
            if not title or not slug:
                continue
            url = f"{SUBSTACK_URL}/p/{slug}"
            if url != ROOT_POST_URL:
                sec = classify_post(title, subtitle)
                cache[sec][url] = title

# 3. Automatické stiahnutie najnovších článkov z hlavného RSS feedu cez rss2json
MAIN_FEED = f"{SUBSTACK_URL}/feed"
API_URL = "https://" + "api.rss2json" + ".com/v1/api.json?rss_url=" + urllib.parse.quote(MAIN_FEED)

try:
    req = urllib.request.Request(API_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        print("Status hlavného RSS feedu:", data.get("status"), "| položiek:", len(data.get("items", [])))
        if data.get("status") == "ok":
            for item in data.get("items", []):
                title = (item.get("title") or "").strip()
                link = (item.get("link") or "").strip().split("?")[0]
                desc = (item.get("description") or "")[:300]
                if not title or not link or link == ROOT_POST_URL:
                    continue
                # Ak článok ešte nie je v žiadnej sekcii, zaradíme ho
                already_exists = any(link in cache[s] for s in ALLOWED_SECTIONS)
                if not already_exists:
                    sec = classify_post(title, desc)
                    cache[sec][link] = title
except Exception as e:
    print("Chyba pri čítaní hlavného RSS:", e)

with open(CACHE_FILE, "w", encoding="utf-8") as f:
    json.dump(cache, f, ensure_ascii=False, indent=2)

lines = [
    f"# [Commognition — Readme (Root)]({ROOT_POST_URL})",
    ""
]

for sec_name in ALLOWED_SECTIONS:
    items = cache[sec_name]
    if not items:
        continue
    lines.append(f"## {sec_name} ({len(items)})")
    for link, title in items.items():
        lines.append(f"- [{title}]({link})")
    lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
