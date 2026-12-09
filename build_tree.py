import csv
import os
import re
from collections import defaultdict

SUBSTACK_URL = "https://substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"

# Rozšírené kľúčové slová pre vaše 7 hlavných konárov
BRANCH_RULES = [
    ("Slovník", [
        "slovník", "definícia", "pojem", "význam", "jazyk", "terminológia",
        "metafora", "slovo", "pomenovanie", "znak", "symbol"
    ]),
    ("Kalibrácia", [
        "kalibrácia", "predikcia", "odhad", "pravdepodobnosť", "chyba", "omyl",
        "istota", "bayesian", "realistický", "miera", "presnosť", "váha", "riziko"
    ]),
    ("Testovanie", [
        "testovanie", "test", "hádanka", "experiment", "dôkaz", "falzifikácia",
        "overenie", "pokus", "simulácia", "úloha", "problém", "riešenie", "paradox"
    ]),
    ("Štruktúrovanie", [
        "štruktúr", "mapa", "bludisko", "toy pomôcka", "hranica", "zásah hranicou",
        "architektúra", "systém", "lešenie", "okraj", "vrstva", "strom", "sieť",
        "hierarchia", "poriadok", "tvar", "priestor", "uzol"
    ]),
    ("Zovšeobecňovanie", [
        "zovšeobecn", "abstrakcia", "fyzikálna poézia", "manifest", "princíp",
        "zákon", "teória", "univerzál", "efektívnej vyčísliteľnosti",
        "nestlačiteľnosť", "pravidlo", "vzor", "invariant", "podstata", "filozofia"
    ]),
    ("Prepájanie", [
        "prepájanie", "prepojenie", "analógia", "kontext", "roj", "multiagent",
        "komunikácia", "dialóg", "commognition", "spĺňanie rényiho sna",
        "vzťah", "most", "spojenie", "rozhovor", "interakcia", "zdieľanie"
    ]),
    ("Naučiteľnosť", [
        "naučiteľnosť", "učenie", "pochopiť", "porozumenie", "počúvanie",
        "tvorivosť", "optimalizácia", "vzdelávanie", "myslenie", "poznanie",
        "intuícia", "pozornosť", "pamäť", "návyk", "zručnosť", "inteligencia", "ai", "llm"
    ])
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

def group_series(items):
    groups = defaultdict(list)
    for title, url in items:
        base = re.split(r'\s+[-–:]\s+', title, maxsplit=1)[0]
        base = re.sub(r'\s+\d+$', '', base).strip()
        if len(base) > 32:
            base = " ".join(base.split()[:3])
        groups[base].append((title, url))

    # Ak má séria 2+ článkov, vytvorí pod-uzol; samostatné články idú PRIAMO pod sekciu
    result = []
    for base, grp in sorted(groups.items(), key=lambda x: len(x[1]), reverse=True):
        if len(grp) >= 2:
            result.append((base, grp))
        else:
            result.append((None, grp))
    return result

lines = [
    f"# [Commognition — Readme (Root)]({ROOT_POST_URL})",
    ""
]

for branch_name, items in tree.items():
    if not items:
        continue
    lines.append(f"## {branch_name} ({len(items)})")
    for sub_name, sub_items in group_series(items):
        if sub_name:
            lines.append(f"### {sub_name} ({len(sub_items)})")
            for title, url in sub_items:
                lines.append(f"- [{title}]({url})")
        else:
            title, url = sub_items[0]
            lines.append(f"- [{title}]({url})")
    lines.append("")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
