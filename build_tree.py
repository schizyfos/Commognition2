import asyncio
import csv
import json
import os
import re
import urllib.parse
import urllib.request
from playwright.async_api import async_playwright

SUBSTACK_URL = "https://" + "ivanbaltay271484" + ".substack.com"
ROOT_POST_URL = f"{SUBSTACK_URL}/p/splnanie-renyiho-sna-0"
CACHE_FILE = "tree_cache.json"
RSS_PROXY = "https://" + "api.rss2json" + ".com/v1/api.json?rss_url="

ALLOWED_SECTIONS = [
    "Prepájanie",
    "Slovník",
    "Kalibrácia",
    "Naučiteľnosť",
    "Zovšeobecňovanie",
    "Testovanie",
    "Štruktúrovanie"
]

cache = {}
if os.path.exists(CACHE_FILE):
    try:
        loaded = json.load(open(CACHE_FILE, "r", encoding="utf-8"))
        if loaded and isinstance(next(iter(loaded.values())), dict) and "section" in next(iter(loaded.values())):
            cache = loaded
    except Exception:
        pass

known_posts = {}
if os.path.exists("posts.csv"):
    with open("posts.csv", mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("is_published", "").lower() != "true":
                continue
            title = (row.get("title") or "").strip()
            raw_id = (row.get("post_id") or "").strip()
            slug = raw_id.split(".", 1)[-1] if "." in raw_id else raw_id
            if not title or not slug:
                continue
            url = f"{SUBSTACK_URL}/p/{slug}"
            if url != ROOT_POST_URL:
                known_posts[url] = title

try:
    req = urllib.request.Request(RSS_PROXY + urllib.parse.quote(f"{SUBSTACK_URL}/feed"), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        if data.get("status") == "ok":
            for item in data.get("items", []):
                title = (item.get("title") or "").strip()
                link = (item.get("link") or "").strip().split("?")[0]
                if title and link and link != ROOT_POST_URL:
                    known_posts[link] = title
except Exception as e:
    print("RSS info:", e)

for url, info in cache.items():
    if url not in known_posts and url != ROOT_POST_URL:
        known_posts[url] = info.get("title", "")

to_check = [u for u in known_posts if u not in cache or cache[u].get("section") not in ALLOWED_SECTIONS + ["OTHER"]]
print(f"Celkovo článkov: {len(known_posts)} | Na overenie sekcie: {len(to_check)}")

async def detect_sections():
    if not to_check:
        return
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
        )
        # Blokujeme obrázky a štýly pre 5x vyššiu rýchlosť načítania
        await context.route("**/*.{png,jpg,jpeg,gif,webp,svg,css,woff,woff2}", lambda route: route.abort())

        sem = asyncio.Semaphore(5)
        done = 0

        async def check_one(url):
            nonlocal done
            async with sem:
                page = await context.new_page()
                try:
                    await page.goto(url, wait_until="domcontentloaded", timeout=25000)
                    await page.wait_for_timeout(800)
                    sec_name = await page.evaluate("""(allowed) => {
                        const links = Array.from(document.querySelectorAll('a[href*="/s/"]'));
                        for (const a of links) {
                            const txt = (a.innerText || a.textContent || '').trim();
                            if (allowed.includes(txt)) return txt;
                        }
                        const bodyText = document.body.innerText.slice(0, 800);
                        for (const s of allowed) {
                            if (bodyText.includes('\\n' + s + '\\n')) return s;
                        }
                        return 'OTHER';
                    }""", ALLOWED_SECTIONS)
                    cache[url] = {"title": known_posts[url], "section": sec_name}
                except Exception as e:
                    print(f"Chyba {url}: {e}")
                finally:
                    await page.close()
                    done += 1
                    if done % 20 == 0 or done == len(to_check):
                        print(f"Hotovo {done}/{len(to_check)}")
                        with open(CACHE_FILE, "w", encoding="utf-8") as f:
                            json.dump(cache, f, ensure_ascii=False, indent=2)

        await asyncio.gather(*(check_one(u) for u in to_check))
        await browser.close()

asyncio.run(detect_sections())

with open(CACHE_FILE, "w", encoding="utf-8") as f:
    json.dump(cache, f, ensure_ascii=False, indent=2)

tree = {sec: [] for sec in ALLOWED_SECTIONS}
for url, title in known_posts.items():
    info = cache.get(url)
    if info and info.get("section") in tree:
        tree[info["section"]].append((info.get("title") or title, url))

lines = [f"# [Commognition]({ROOT_POST_URL})", ""]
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

