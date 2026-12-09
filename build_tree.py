import csv
import urllib.request
import xml.etree.ElementTree as ET
import os
import re
from collections import defaultdict

SUBSTACK_URL = "https://ivanbaltay271484.substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"

# Presné názvy vašich 7 sekcií z menu + možné URL slugy
SECTION_CANDIDATES = {
    "Naučiteľnosť": ["naucitelnost", "naucitelnost-1"],
    "Testovanie": ["testovanie"],
    "Štruktúrovanie": ["strukturovanie", "struktura"],
    "Zovšeobecňovanie": ["zovseobecnovanie", "abstrakcia"],
    "Prepájanie": ["prepajanie"],
    "Kalibrácia": ["kalibracia"],
    "Slovník": ["slovnik"]
}

def fetch_url(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
        }
    )
    with urllib.request.urlopen(req, timeout=12) as resp:
        return resp.read().decode("utf-8", errors="ignore")

# 1. Zistenie skutočných URL slugov priamo z HTML úvodnej stránky Substacku
discovered_slugs = {}
try:
    homepage_html = fetch_url(SUBSTACK_URL)
    # Hľadáme odkazy typu /s/nieco" ... >Názov sekcie<
    matches = re.findall(r'href=["\'](?:https://ivanbaltay271484\.substack\.com)?/s/([^"\'/?#]+)["\'][^>]*>([^<]+)<', homepage_html)
    for slug, label in matches:
        clean_label = label.strip()
        if clean_label and clean_label.lower() != "home":
            discovered_slugs[clean_label] = slug
except Exception:
    pass

# Spojenie automaticky nájdených sekcií so záložnými kandidátmi
active_sections = {}
for sec_name, slugs in SECTION_CANDIDATES.items():
    if sec_name in discovered_slugs:
        active_sections[sec_name] = discovered_slugs[sec_name]
    else:
        active_sections[sec_name] = slugs[0]

# Pridáme aj prípadné ďalšie sekcie nájdené v menu
for label, slug in discovered_slugs.items():
    if label not in active_sections:
        active_sections[label] = slug

tree = {sec: [] for sec in active_sections}
assigned_urls = {ROOT_POST_URL}

# 2. Načítanie článkov pre každú zo 7 sekcií cez ich RSS feed
for sec_name, slug in active_sections.items():
    feed_url = f"{SUBSTACK_URL}/s/{slug}/feed"
    try:
        xml_text = fetch_url(feed_url)
        root = ET.fromstring(xml_text)
        for item in root.findall("./channel/item"):
            title = item.find("title").text.strip()
            link = item.find("link").text.strip().split("?")[0]
            if link not in assigned_urls:
                tree[sec_name].append((title, link))
                assigned_urls.add(link)
    except Exception:
        continue

# 3. Načítanie starších článkov z posts.csv (ktoré už neboli v najnovšom RSS)
archive_posts = []
if os.path.exists("posts.csv"):
    with open("posts.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("is_published", "").lower() != "true":
                continue
            title = (row.get("title") or "").strip()
            raw_id = (row.get("post_id") or "").strip()
            date_str = (row.get("post_date") or "")[:7]  # napr. "2026-11"
            slug = raw_id.split(".", 1)[-1] if "." in raw_id else raw_id
            if not title or not slug:
                continue
            url = f"{SUBSTACK_URL}/p/{slug}"
            if url not in assigned_urls:
                archive_posts.append((title, url, date_str))
                assigned_urls.add(url)

# Pomocná funkcia na vytvorenie prehľadných pod-konárov (sérií)
def make_subbranches(items):
    groups = defaultdict(list)
    for title, url in items:
        # Odstráni čísla na konci (napr. "Fyzikálna poézia 11 - ..." -> "Fyzikálna poézia")
        base = re.split(r'\s+[-–:]\s+', title, maxsplit=1)[0]
        base = re.sub(r'\s+\d+$', '', base).strip()
        if len(base) > 35:
            base = " ".join(base.split()[:3])
        groups[base].append((title, url))
    
    merged = defaultdict(list)
    for base, grp in groups.items():
        if len(grp) >= 2:
            merged[base].extend(grp)
        else:
            merged["Jednotlivé príspevky"].extend(grp)
    return merged

# 4. Zápis stromu do README.md
lines = [
    f"# [Commognition — Readme (Root)]({ROOT_POST_URL})",
    ""
]

for sec_name, items in tree.items():
    if not items:
        continue
    lines.append(f"## {sec_name} ({len(items)})")
    subs = make_subbranches(items)
    for sub_name, sub_items in sorted(subs.items(), key=lambda x: len(x[1]), reverse=True):
        if len(sub_items) > 1:
            lines.append(f"### {sub_name} ({len(sub_items)})")
            for title, url in sub_items:
                lines.append(f"- [{title}]({url})")
        else:
            title, url = sub_items[0]
            lines.append(f"- [{title}]({url})")
    lines.append("")

# Starší archív z CSV rozdelený prehľadne po mesiacoch (aby nevznikol 200-riadkový stĺpec)
if archive_posts:
    lines.append(f"## Archív starších textov ({len(archive_posts)})")
    by_month = defaultdict(list)
    for title, url, month in archive_posts:
        by_month[month or "Staršie"].append((title, url))
    for month in sorted(by_month.keys(), reverse=True):
        m_items = by_month[month]
        lines.append(f"### {month} ({len(m_items)})")
        for title, url in m_items:
            lines.append(f"- [{title}]({url})")
    lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

