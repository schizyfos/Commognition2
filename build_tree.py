import json
from playwright.sync_api import sync_playwright

SUBSTACK_URL = "https://ivanbaltay271484.substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"

ALLOWED_SECTIONS = [
    "Prepájanie",
    "Slovník",
    "Kalibrácia",
    "Naučiteľnosť",
    "Zovšeobecňovanie",
    "Testovanie",
    "Štruktúrovanie"
]

all_posts = []
section_map = {}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.goto(SUBSTACK_URL, wait_until="networkidle", timeout=30000)

    # Získanie presnej mapy sekcií (ID -> Názov) priamo zo stránky
    sections_data = page.evaluate("""() => {
        try {
            const pub = window._preloads?.pub || window._preloads?.publication || {};
            return (pub.sections || []).map(s => ({ id: s.id, name: s.name }));
        } catch (e) { return []; }
    }""")
    for s in sections_data:
        if s.get("id") and s.get("name"):
            section_map[s["id"]] = s["name"].strip()

    # Stiahnutie všetkých článkov cez interné fetch priamo v kontexte prehliadača
    all_posts = page.evaluate("""async () => {
        let posts = [], offset = 0;
        while (true) {
            const resp = await fetch(`/api/v1/archive?sort=new&offset=${offset}&limit=50`);
            if (!resp.ok) break;
            const data = await resp.json();
            if (!Array.isArray(data) || data.length === 0) break;
            posts.push(...data);
            if (data.length < 50) break;
            offset += 50;
        }
        return posts;
    }""")
    browser.close()

tree = {sec: [] for sec in ALLOWED_SECTIONS}

for post in all_posts:
    title = (post.get("title") or "").strip()
    slug = (post.get("slug") or "").strip()
    if not title or not slug:
        continue
    url = f"{SUBSTACK_URL}/p/{slug}"
    if url == ROOT_POST_URL:
        continue

    sid = post.get("section_id")
    sec_name = section_map.get(sid) or (post.get("section") or {}).get("name") or ""
    sec_name = sec_name.strip()

    if sec_name in tree:
        tree[sec_name].append((title, url))

lines = [
    f"# [Commognition — Readme (Root)]({ROOT_POST_URL})",
    ""
]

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


