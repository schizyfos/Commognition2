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

cache = {name: {} for name in ALLOWED_SECTIONS}
if os.path.exists(CACHE_FILE):
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            loaded = json.load(f)
            for name in ALLOWED_SECTIONS:
                cache[name] = loaded.get(name, {})
    except Exception:
        pass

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

MAIN_FEED = f"{SUBSTACK_URL}/feed"
API_URL = "https://" + "api.rss2json" + ".com/v1/api.json?rss_url=" + urllib.parse.quote(MAIN_FEED)

try:
    req = urllib.request.Request(API_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        if data.get("status") == "ok":
            for item in data.get("items", []):
                title = (item.get("title") or "").strip()
                link = (item.get("link") or "").strip().split("?")[0]
                desc = (item.get("description") or "")[:300]
                if not title or not link or link == ROOT_POST_URL:
                    continue
                if not any(link in cache[s] for s in ALLOWED_SECTIONS):
                    sec = classify_post(title, desc)
                    cache[sec][link] = title
except Exception as e:
    print("RSS info:", e)

with open(CACHE_FILE, "w", encoding="utf-8") as f:
    json.dump(cache, f, ensure_ascii=False, indent=2)

# 1. Zápis README.md
lines = [f"# [Commognition — Readme (Root)]({ROOT_POST_URL})", ""]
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

# 2. Zápis čistého, okamžite čitateľného interaktívneho stromu do index.html
tree_data = {
    "name": "Commognition — Readme (Root)",
    "url": ROOT_POST_URL,
    "children": [
        {
            "name": f"{sec} ({len(cache[sec])})",
            "children": [{"name": title, "url": link} for link, title in cache[sec].items()]
        }
        for sec in ALLOWED_SECTIONS if cache[sec]
    ]
}

html_template = f"""<!DOCTYPE html>
<html lang="sk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Commognition — Dynamic Quine Tree</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 0; padding: 32px; background: #fafafa; color: #1a1a1a; }}
  .container {{ max-width: 1100px; margin: 0 auto; }}
  .root {{ font-size: 24px; font-weight: 700; margin-bottom: 24px; padding-bottom: 12px; border-bottom: 2px solid #e0e0e0; }}
  .root a {{ color: #0056b3; text-decoration: none; }}
  .root a:hover {{ text-decoration: underline; }}
  .tree {{ display: flex; gap: 32px; align-items: flex-start; flex-wrap: wrap; }}
  .branches {{ flex: 0 0 280px; display: flex; flex-direction: column; gap: 10px; }}
  .branch-btn {{ text-align: left; padding: 12px 16px; font-size: 18px; font-weight: 600; background: #fff; border: 2px solid #dcdcdc; border-radius: 8px; cursor: pointer; transition: all 0.15s; display: flex; justify-content: space-between; align-items: center; }}
  .branch-btn:hover {{ border-color: #0056b3; background: #f0f7ff; }}
  .branch-btn.active {{ border-color: #0056b3; background: #0056b3; color: #fff; }}
  .articles {{ flex: 1; min-width: 300px; background: #fff; padding: 24px; border-radius: 8px; border: 1px solid #e0e0e0; min-height: 300px; }}
  .articles h2 {{ margin-top: 0; font-size: 21px; color: #0056b3; border-bottom: 1px solid #eee; padding-bottom: 10px; }}
  .articles ul {{ list-style: none; padding: 0; margin: 0; }}
  .articles li {{ margin-bottom: 10px; padding-left: 16px; position: relative; font-size: 17px; line-height: 1.45; }}
  .articles li::before {{ content: "→"; position: absolute; left: 0; color: #888; }}
  .articles a {{ color: #222; text-decoration: none; }}
  .articles a:hover {{ color: #0056b3; text-decoration: underline; }}
  .hint {{ color: #666; font-size: 17px; margin-top: 40px; text-align: center; }}
</style>
</head>
<body>
<div class="container">
  <div class="root"><a href="{ROOT_POST_URL}" target="_blank">Commognition — Readme (Root)</a></div>
  <div class="tree">
    <div class="branches" id="branches"></div>
    <div class="articles" id="articles">
      <div class="hint">← Kliknite na niektorú zo 7 sekcií vľavo pre zobrazenie jej článkov</div>
    </div>
  </div>
</div>
<script>
const DATA = {json.dumps(tree_data, ensure_ascii=False)};
const branchesEl = document.getElementById("branches");
const articlesEl = document.getElementById("articles");

DATA.children.forEach((branch, idx) => {{
  const btn = document.createElement("button");
  btn.className = "branch-btn";
  btn.textContent = branch.name;
  btn.onclick = () => {{
    document.querySelectorAll(".branch-btn").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    articlesEl.innerHTML = `<h2>${{branch.name}}</h2><ul>` +
      branch.children.map(item => `<li><a href="${{item.url}}" target="_blank">${{item.name}}</a></li>`).join("") +
      `</ul>`;
  }};
  branchesEl.appendChild(btn);
}});
</script>
</body>
</html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_template)

