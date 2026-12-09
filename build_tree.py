import re
from collections import defaultdict
from playwright.sync_api import sync_playwright

SUBSTACK_URL = "https://" + "ivanbaltay271484" + ".substack.com"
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

tree = {name: [] for name in ALLOWED_SECTIONS}

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=["--disable-blink-features=AutomationControlled"]
    )
    context = browser.new_context(
        viewport={"width": 1600, "height": 900},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()

    # 1. Otvoríme priamo článok (obíde uvítaciu stenu na domovskej stránke)
    page.goto(ROOT_POST_URL, wait_until="domcontentloaded", timeout=45000)
    page.wait_for_timeout(2000)

    # 2. Stiahneme kompletný archív všetkých ~195 článkov
    all_posts = page.evaluate("""async () => {
        let res = [], offset = 0;
        while (true) {
            const r = await fetch(`/api/v1/archive?sort=new&offset=${offset}&limit=50`);
            if (!r.ok) break;
            const d = await r.json();
            if (!Array.isArray(d) || d.length === 0) break;
            res.push(...d);
            if (d.length < 50) break;
            offset += 50;
        }
        return res;
    }""")

    print(f"Celkovo stiahnutých článkov z API: {len(all_posts)}")

    # 3. Zoskupíme články podľa ich číselného section_id
    by_sid = defaultdict(list)
    for post in all_posts:
        title = (post.get("title") or "").strip()
        slug = (post.get("slug") or "").strip()
        sid = post.get("section_id")
        if not title or not slug or not sid:
            continue
        url = f"{SUBSTACK_URL}/p/{slug}"
        if url != ROOT_POST_URL:
            by_sid[sid].append((title, url))

    print(f"Nájdené unikátne ID sekcií: { {k: len(v) for k, v in by_sid.items()} }")

    # 4. Pre každé section_id zistíme jeho presný názov otvorením 1 ukážkového článku
    for sid, items in by_sid.items():
        sample_url = items[0][1]
        page.goto(sample_url, wait_until="domcontentloaded", timeout=35000)
        page.wait_for_timeout(1500)

        sec_name = page.evaluate("""() => {
            const el = document.querySelector('a[href*="/s/"]');
            return el ? (el.innerText || el.textContent || '').trim() : '';
        }""")

        print(f"ID {sid} ({len(items)} článkov) -> '{sec_name}'")
        if sec_name in tree:
            tree[sec_name].extend(items)

    browser.close()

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

