vimport re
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
    page.goto(SUBSTACK_URL, wait_until="domcontentloaded", timeout=45000)
    page.wait_for_timeout(2500)

    # Ak je v hornom menu tlačidlo "More", klikneme naň, aby sa zobrazili všetky sekcie
    try:
        more_btn = page.locator("button:has-text('More'), a:has-text('More')").first
        if more_btn.is_visible():
            more_btn.click()
            page.wait_for_timeout(1000)
    except Exception:
        pass

    # Prečítame všetky reálne odkazy /s/... z navigácie (aj zo skrytého menu More)
    nav_links = page.evaluate("""() => {
        return Array.from(document.querySelectorAll('a[href*="/s/"]')).map(a => ({
            name: (a.innerText || a.textContent || '').trim(),
            href: a.href.split('?')[0]
        }));
    }""")

    section_urls = {}
    for item in nav_links:
        name = item["name"]
        if name in ALLOWED_SECTIONS and name not in section_urls:
            section_urls[name] = item["href"]

    print("Nájdené sekcie v menu:", section_urls)

    for sec_name in ALLOWED_SECTIONS:
        sec_url = section_urls.get(sec_name)
        if not sec_url:
            print(f"Sekcia '{sec_name}' sa nenašla v menu.")
            continue

        captured_id = []
        def handle_request(req):
            if "/api/v1/archive" in req.url and "section_id=" in req.url:
                m = re.search(r"section_id=(\d+)", req.url)
                if m:
                    captured_id.append(m.group(1))

        page.on("request", handle_request)
        page.goto(sec_url, wait_until="domcontentloaded", timeout=35000)
        page.wait_for_timeout(2000)
        page.remove_listener("request", handle_request)

        html = page.content()
        if not captured_id:
            m = re.search(r'"section_id"\s*:\s*(\d+)', html)
            if m:
                captured_id.append(m.group(1))

        posts = []
        if captured_id:
            sid = captured_id[0]
            posts = page.evaluate(f"""async () => {{
                let res = [], offset = 0;
                while (true) {{
                    const r = await fetch(`/api/v1/archive?sort=new&section_id={sid}&offset=${{offset}}&limit=50`);
                    if (!r.ok) break;
                    const d = await r.json();
                    if (!Array.isArray(d) || d.length === 0) break;
                    res.push(...d);
                    if (d.length < 50) break;
                    offset += 50;
                }}
                return res;
            }}""")

        for post in posts:
            title = (post.get("title") or "").strip()
            pslug = (post.get("slug") or "").strip()
            if not title or not pslug:
                continue
            url = f"{SUBSTACK_URL}/p/{pslug}"
            if url != ROOT_POST_URL:
                tree[sec_name].append((title, url))

        print(f"{sec_name}: {len(tree[sec_name])} článkov")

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

