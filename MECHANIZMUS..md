# Mechanizmus spolupráce: `quine.yml`, `build_tree.py`, `tree_cache.json`, `posts.csv`, `README.md` a `index.html`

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

## 1. Orchestrátor: `.github/workflows/quine.yml`
* **Trigger:** Beží každú hodinu (`cron: '0 * * * *'`) alebo manuálne (`workflow_dispatch`).
* **Pipeline:**
  1. Spustí dátovú vrstvu (`python build_tree.py`).
  2. Skompiluje `README.md` do samostatného, offline HTML (`npx markmap-cli README.md -o index.html --no-open --offline --no-toolbar`).
  3. **Runtime injektáž (Monkey-patching):** Pred `Markmap.create` vloží vlastný JS wrapper a CSS, ktoré nastavia počiatočné zbalenie 1. úrovne (`fold: 1`), mierku (`maxInitialScale: 1.15`), všeobecný akordeón (`depth >= 1` automaticky zbalí ostatných súrodencov) a dynamické prispôsobenie plátna (`mm.fit()`).
  4. **Quine slučka:** Ak nastala zmena, spraví `git commit` a `git push` späť do repozitára (`main`), čím automaticky spustí nasadenie na GitHub Pages.

---

## 2. Dátový agregátor: `build_tree.py`
* **Zber nových článkov:** Primárne dopytuje Substack JSON API (`/api/v1/posts?limit=50`) pre presný názov sekcie (`section_name`); pri blokácii (Cloudflare `403`) prepína na RSS proxy (`rss2json`) s kľúčovou heuristikou.
* **Koreň stromu:** Príspevok `/p/splnanie-renyiho-sna-0` je vyhradený pre koreňový uzol (`# [Commognition]`) a nezaradzuje sa medzi vetvy.
* **Povolené sekcie (7 hlavných vetiev):**
  1. `Prepájanie`
  2. `Slovník`
  3. `Kalibrácia`
  4. `Naučiteľnosť`
  5. `Zovšeobecňovanie`
  6. `Testovanie`
  7. `Štruktúrovanie`
* **Štruktúrovanie a paginácia (Chunking):** Zoradí články zostupne (`reverse=True`) podľa dátumu. Prvých 10 položiek sekcie zapíše priamo ako uzly 2. úrovne, zvyšok rozdelí po 10 kusoch do zbalených podvetiev (`- 11–20` s direktívou `markmap: fold`), aby strom pri rozkliknutí zostal vždy čitateľný.

---

## 3. Dátové úložiská: `tree_cache.json` a `posts.csv`
* **`posts.csv`:** Historický export zo Substacku. Slúži ako zdroj presných titulkov a ISO dátumov (`post_date`) starších príspevkov.
* **`tree_cache.json`:** Perzistentná JSON databáza uchovávajúca mapovanie sekcií naprieč behmi workflowu:

~~~json
{
  "https://substack.com": {
    "title": "Názov príspevku",
    "section": "Prepájanie",
    "date": "2026-12-01T10:00:00.000Z"
  }
}
~~~

---

## 4. Medzivrstva: `README.md`
* Deklaratívny zdroj stromovej štruktúry v Markdown formáte (`#` koreň, `##` sekcie s počtom článkov, `- ` položky a zbalené podvetvy).
* Je plne generovaný skriptom `build_tree.py` a slúži výlučne ako vstup pre `markmap-cli`.

---

## 5. Výstupný artefakt: `index.html`
* Statická, samostatná webová aplikácia (~359 KB — obsahuje D3, Markmap knižnicu, dáta aj injektovaný akordeón v jednom súbore).
* **Pravidlo:** Nikdy sa neupravuje manuálne — pri každom behu `quine.yml` sa deterministicky pregeneruje z `README.md`.

