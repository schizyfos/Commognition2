# Commognition Dynamic Quine Tree — Technická architektúra a Troubleshooting

Systém funguje ako autonómny, seba-aktualizujúci (Quine) CI/CD pipeline nad GitHub Actions a GitHub Pages:

~~~
+--------------------+   +-----------+   +-----------------+
| Substack API / RSS | + | posts.csv | + | tree_cache.json |
+--------------------+   +-----------+   +-----------------+
                                |
                                v  (spusta quine.yml kazdu hodinu)
                        +---------------+
                        | build_tree.py |
                        +---------------+
                                |
                                v  (generuje hierarchiu a chunking)
                        +---------------+
                        |   README.md   |
                        +---------------+
                                |
                                v  (kompiluje markmap-cli --offline)
                        +---------------+
                        |  index.html   | <-- (injektuje akordeon & auto-fit)
                        +---------------+
                                |
                                v  (git commit & push do main)
                        +---------------+
                        | GitHub Pages  |
                        +---------------+
~~~

---

## 1. Prehľad súborov (Architektúra)
* **`posts.csv`** — Historický zdroj pravdy (export zo Substacku). Poskytuje presné názvy a ISO dátumy (`post_date`) starších príspevkov.
* **`tree_cache.json`** — Perzistentná JSON databáza (`URL -> {title, section, date}`). Zabraňuje strate mapovania sekcií pri nedostupnosti Substack API.
* **`build_tree.py`** — Dátový agregátor a generátor štruktúry. Spája dáta, radí ich chronologicky a zapisuje hierarchiu do `README.md`.
* **`README.md`** — Medzivrstva v Markdown formáte s Markmap direktívami (`<!-- markmap: fold -->`).
* **`.github/workflows/quine.yml`** — CI/CD automatizácia (GitHub Actions). Spúšťa build, kompiluje `index.html` a vkladá klientský runtime skript.
* **`index.html`** — Výstupný artefakt pre GitHub Pages (~359 KB, generovaný výlučne strojom, nikdy neupravovať manuálne).

---

## 2. Dátový tok (`build_tree.py`)
1. **Inicializácia pamäte:** Načíta existujúci stav z `tree_cache.json`.
2. **Synchronizácia histórie:** Prejde `posts.csv`, prepíše názvy článkov a doplní ISO dátumy (`post_date`) pre presné radenie.
3. **Zber nových príspevkov (Primárny):** Dopytuje Substack JSON API (`/api/v1/posts?limit=50`) pre získanie presného atribútu `section_name`.
4. **Zber nových príspevkov (Záložný):** Ak API vráti `403 Forbidden`, siahne po verejnom RSS feede cez `rss2json` proxy a zaradí článok heuristikou podľa kľúčových slov v titulku.
5. **Zápis a triedenie:** Uloží aktualizovaný stav do `tree_cache.json`. Zoradí všetky položky zostupne (`reverse=True`) podľa dátumu.
6. **Chunking (Paginácia stromu):**
   * Prvých `CHUNK_SIZE = 10` položiek sekcie zapíše priamo ako uzly 2. úrovne (`- [Title](URL)`).
   * Zvyšné položky rozseká po 10 kusoch do zbalených podvetiev (`- 11–20` s direktívou `markmap: fold`), čím garantuje čitateľnú výšku plátna pri rozbalení.

---

## 3. Build a klientský runtime (`.github/workflows/quine.yml`)
* **Trigger:** Každú hodinu (`cron: '0 * * * *'`) alebo manuálne (`workflow_dispatch`).
* **Kompilácia:** `npx markmap-cli README.md -o index.html --no-open --offline --no-toolbar` vytvorí samostatný (offline) HTML súbor bez nástrojovej lišty.
* **Monkey-patching (`Markmap.create`):** Do vygenerovaného HTML injektuje obalovaciu funkciu okolo `Markmap.create`:
  * **Počiatočný stav:** Všetkým uzlom 1. úrovne (`depth === 1`) nastaví `payload.fold = 1` (zbalené sekcie) a mierku `maxInitialScale: 1.15`.
  * **Akordeón (`click` listener):** Pri kliknutí na uzol s `depth >= 1` prejde strom, nájde súrodencov na rovnakej úrovni a nastaví im `fold = 1`.
  * **Auto-fit:** Po každom kliknutí (s oneskorením `30 ms` na dokončenie DOM prepočtu) a pri zmene okna (`resize`) zavolá `mm.fit()`.
* **Quine slučka:** Cez `git pull --rebase` a `git push` uloží zmenené súbory (`README.md`, `index.html`, `tree_cache.json`) späť do vetvy `main`, čím automaticky spustí nasadenie na GitHub Pages.

---

## 4. Troubleshooting & Manuálna obnova cez Chromium Console

### Kedy použiť manuálnu extrakciu
* Substack API na GitHub Actions zlyhá (`HTTP 403 Forbidden` / Cloudflare ochrana) a nový článok sa cez RSS záložnú heuristiku zaradil do nesprávnej sekcie.
* Potrebujete jednorazovo znova vygenerovať `tree_cache.json` z nového exportu `posts.csv`.

### Krok 1: Povolenie vkladania v konzole
Otvorte doménu vašej publikácie (`https://substack.com`) kvôli **Same-Origin Policy**, stlačte `F12` → **Console**, napíšte nasledujúci príkaz a potvrďte klávesom `Enter`:

~~~text
allow pasting
~~~

### Krok 2: Extrakčný JavaScript kód
Vložte celý nasledujúci skript do konzoly a stlačte `Enter`. V ľavom hornom rohu stránky sa zobrazí modré tlačidlo pre výber súboru `posts.csv`:

~~~javascript
(() => {
  const btn = document.createElement("input");
  btn.type = "file";
  btn.accept = ".csv";
  btn.style = "position:fixed;top:20px;left:20px;z-index:999999;padding:16px;background:#0066ff;color:#fff;font-size:16px;border-radius:8px;cursor:pointer;";
  btn.onchange = async (e) => {
    const allowed = ["Prepájanie","Slovník","Kalibrácia","Naučiteľnosť","Zovšeobecňovanie","Testovanie","Štruktúrovanie"];
    const csvText = await e.target.files[0].text();
    const lines = csvText.split(/\r?\n/).slice(1);
    const items = [];
    for (const line of lines) {
      if (!line.includes(",true,")) continue;
      const parts = line.split(",");
      const rawId = parts[0]?.trim();
      const slug = rawId?.includes(".") ? rawId.split(".")[1] : rawId;
      if (!slug || slug === "splnanie-renyiho-sna-0") continue;
      const match = line.match(/,true,[^,]*,([^,"]+|"[^"]+")/);
      const title = match ? match[1].replace(/^"|"$/g, "") : slug;
      items.push({ url: location.origin + "/p/" + slug, title });
    }

    const cache = {};
    for (let i = 0; i < items.length; i += 10) {
      await Promise.all(items.slice(i, i + 10).map(async ({ url, title }) => {
        try {
          const html = await (await fetch(url)).text();
          const doc = new DOMParser().parseFromString(html, "text/html");
          doc.querySelectorAll("script, style").forEach(el => el.remove());
          const cleanText = (doc.body?.textContent || "").slice(0, 600);
          let sec = "OTHER";
          for (const s of allowed) {
            if (cleanText.includes(s)) { sec = s; break; }
          }
          cache[url] = { title: title.trim(), section: sec };
        } catch (err) {}
      }));
      console.log(`Progress: ${Math.min(i + 10, items.length)}/${items.length}`);
    }

    btn.remove();
    window.HOTOVY_JSON = JSON.stringify(cache, null, 2);
    console.log("DONE. Spustite: copy(window.HOTOVY_JSON)");
  };
  document.body.appendChild(btn);
})();
~~~

### Krok 3: Export do schránky a uloženie na GitHub
Po výpise `DONE` v konzole skopírujte dáta do systémovej schránky príkazom:

~~~javascript
copy(window.HOTOVY_JSON)
~~~

Obsah schránky následne vložte (`Ctrl + V`) priamo do súboru `tree_cache.json` na GitHube a manuálne spustite workflow (`Actions → Run workflow`).

### Najčastejšie chyby a príčiny
* **Na webe sa nezobrazila zmena po zelenom builde:** GitHub Pages nasadzuje zmeny s oneskorením (30–60 s) a prehliadač cachuje 359 KB `index.html`. Použite hard-reload (`Ctrl + Shift + R`) alebo query parameter (`?v=1`).
* **`HTTP Error 403` v kroku `Build Tree`:** Očakávané správanie pri Cloudflare blokácii na IP adresách GitHub runnerov; skript automaticky prepína na RSS fallback a zachováva existujúce dáta z `tree_cache.json`.
* **Zle zaradený jednotlivý článok z RSS:** Otvorte `tree_cache.json` na GitHube, nájdite URL článku a ručne prepíšte hodnotu kľúča `"section"` na jeden zo 7 povolených názvov.

