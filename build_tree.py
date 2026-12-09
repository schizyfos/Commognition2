python
import urllib.request
import xml.etree.ElementTree as ET
import re
from collections import defaultdict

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

def get_subbranch(title):
    # Automaticky zoskupí série (napr. "Spĺňanie Rényiho sna 1" -> "Spĺňanie Rényiho sna")
    clean = re.sub(r'[\s\-–:]+(\d+|I+|V+|X+)$', '', title).strip()
    if ":" in clean:
        return clean.split(":", 1)[0].strip()
    if "–" in clean:
        return clean.split("–", 1)[0].strip()
    return clean if len(clean) < 40 else "Ostatné dialógy"

# Nastavenie Markmapu: na začiatku rozbalí LEN prvé 2 úrovne (Root + Hlavné sekcie)
lines = [
    "---",
    "markmap:",
    "  initialExpandLevel: 2",
    "  maxWidth: 300",
    "---",
    "",
    f"# [Commognition — Readme (Root)]({ROOT_POST_URL})",
    ""
]

for slug, sec_name in SECTIONS.items():
    feed_url = f"{SUBSTACK_URL}/s/{slug}/feed"
    subbranches = defaultdict(list)
    try:
        req = urllib.request.Request(feed_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            root = ET.fromstring(response.read())
            for item in root.findall("./channel/item"):
                title = item.find("title").text.strip()
                link = item.find("link").text.strip().split("?")[0]
                if link == ROOT_POST_URL:
                    continue
                branch = get_subbranch(title)
                subbranches[branch].append((title, link))
    except Exception:
        continue

    if subbranches:
        lines.append(f"## {sec_name}")
        for branch, items in subbranches.items():
            # Ak má séria viac článkov, vytvorí pod-konár; ak je článok sám, dá ho priamo
            if len(items) > 1:
                lines.append(f"### {branch} ({len(items)})")
                for title, link in items:
                    lines.append(f"- [{title}]({link})")
            else:
                title, link = items[0]
                lines.append(f"- [{title}]({link})")
        lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
