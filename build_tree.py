import csv
import urllib.request
import xml.etree.ElementTree as ET
import os

SUBSTACK_URL = "https://substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"

SECTIONS = {
    "main": "How to? (Root)",
    "abstrakcia": "Prepájanie",
    "struktura": "Štruktúrovanie",
    "kalibracia": "Kalibrácia",
    "slovnik": "Slovník",
    "lesenie": "Príklady dobrej každodennosti (Lešenie)"
}

tree = {name: {} for name in SECTIONS.values()}
active_sections = set()

if os.path.exists("posts.csv"):
    with open("posts.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("is_published", "").lower() == "true":
                sec_slug = row.get("section_slug", "main") or "main"
                if sec_slug not in SECTIONS:
                    continue
                title = row.get("title", "").strip()
                slug = row.get("post_id", "").split(".", 1)[-1]
                sec_name = SECTIONS[sec_slug]
                url = f"{SUBSTACK_URL}/p/{slug}"
                if title and slug:
                    tree[sec_name][url] = title

for slug, sec_name in SECTIONS.items():
    feed_url = f"{SUBSTACK_URL}/s/{slug}/feed"
    try:
        req = urllib.request.Request(feed_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            xml_data = response.read()
            root = ET.fromstring(xml_data)
            items = root.findall("./channel/item")
            if items:
                active_sections.add(sec_name)
            for item in items:
                title = item.find("title").text.strip()
                link = item.find("link").text.strip().split("?")[0]
                tree[sec_name][link] = title
    except Exception:
        continue

lines = [
    f"# [Commognition — Readme (Root)]({ROOT_POST_URL})",
    "",
    "Dynamický strom dialógov a štruktúr z [Commognition](https://substack.com).",
    ""
]

for sec_name, posts in tree.items():
    valid_posts = {u: t for u, t in posts.items() if u != ROOT_POST_URL}
    if valid_posts and (sec_name in active_sections or os.path.exists("posts.csv")):
        lines.append(f"## {sec_name}")
        for url, title in valid_posts.items():
            lines.append(f"- [{title}]({url})")
        lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
