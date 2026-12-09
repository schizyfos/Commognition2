python
import csv
import os
import re
from collections import defaultdict

SUBSTACK_URL = "https://substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"

# Pravidlá pre vaše 7 hlavných konárov (kľúčové slová v názve alebo podnadpise)
BRANCH_RULES = [
    ("Slovník", ["slovník", "definícia", "pojem", "význam", "jazyk", "terminológia", "metafora"]),
    ("Kalibrácia", ["kalibrácia", "predikcia", "odhad", "pravdepodobnosť", "chyba", "omyl", "istota", "bayesian", "realistický"]),
    ("Testovanie", ["testovanie", "test", "hádanka", "experiment", "dôkaz", "falzifikácia", "overenie", "pokus"]),
    ("Štruktúrovanie", ["štruktúr", "mapa", "bludisko", "toy pomôcka", "hranica", "zásah hranicou", "architektúra", "systém", "lešenie", "okraj"]),
    ("Zovšeobecňovanie", ["zovšeobecn", "abstrakcia", "fyzikálna poézia", "manifest", "princíp", "zákon", "teória", "univerzál", "efektívnej vyčísliteľnosti", "nestlačiteľnosť"]),
    ("Prepájanie", ["prepájanie", "prepojenie", "analógia", "kontext", "roj", "multiagent", "komunikácia", "dialóg", "commognition", "spĺňanie rényiho sna"]),
    ("Naučiteľnosť", ["naučiteľnosť", "učenie", "pochopiť", "porozumenie", "počúvanie", "tvorivosť", "optimalizácia", "vzdelávanie", "myslenie", "poznanie"])
]

tree = {branch: [] for branch, _ in BRANCH_RULES}
tree["Ostatné nezaradené"] = []

if os.path.exists("posts.csv"):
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
            if url == ROOT_POST_URL:
                continue

            search_text = f"{title} {subtitle}".lower()
            matched_branch = None
            for branch_name, keywords in BRANCH_RULES:
                if any(kw in search_text for kw in keywords):
                    matched_branch = branch_name
                    break

            if matched_branch:
                tree[matched_branch].append((title, url))
            else:
                tree["Ostatné nezaradené"].append((title, url))

def make_subbranches(items):
    groups = defaultdict(list)
    for title, url in items:
        # Zoskupí série podľa textu pred pomlčkou/dvojbodkou alebo bez koncového čísla
        base = re.split(r'\s+[-–:]\s+', title, maxsplit=1)[0]
        base = re.sub(r'\s+\d+$', '', base).strip()
        if len(base) > 32:
            base = " ".join(base.split()[:3])
        groups[base].append((title, url))

    merged = defaultdict(list)
    for base, grp in groups.items():
        if len(grp) >= 2:
            merged[base].extend(grp)
        else:
            merged["Samostatné texty"].extend(grp)
    return merged

lines = [
    f"# [Commognition — Readme (Root)]({ROOT_POST_URL})",
    ""
]

for branch_name, items in tree.items():
    if not items:
        continue
    lines.append(f"## {branch_name} ({len(items)})")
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

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
