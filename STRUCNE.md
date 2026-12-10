# Automatická reťazová reakcia po publikovaní nového článku na Substacku

Celý životný cyklus od zverejnenia príspevku až po jeho zobrazenie v živom strome prebieha bez manuálneho zásahu v troch krokoch:

~~~
[Nový článok na Substacku]
             │
             ▼  (do 60 minút)
  1. Hodinový spúšťač (cron)
             │
             ▼
  2. Zber a zatriedenie (build_tree.py)
             │
             ▼
  3. Prestavba a nasadenie (Markmap + GitHub Pages)
             │
             ▼
  [Aktualizovaný živý strom]
~~~

---

## 1. Hodinový spúšťač (`cron: '0 * * * *'`)
* Najneskôr do **60 minút** od publikovania nového článku sa na GitHube automaticky spustí workflow definovaný v `.github/workflows/quine.yml`.

## 2. Zber a zatriedenie (`build_tree.py`)
* Skript stiahne nový článok (primárne cez Substack API so skutočným názvom sekcie, prípadne cez záložný RSS feed s kľúčovou heuristikou).
* Zapíše nový záznam do perzistentnej pamäte `tree_cache.json`.
* Umiestni odkaz na nový článok na **úplný začiatok** príslušnej sekcie v `README.md` (do prvej desiatky priamo viditeľných článkov).

## 3. Prestavba a nasadenie (`index.html` & GitHub Pages)
* Nástroj `markmap-cli` skompiluje z aktualizovaného `README.md` nový súbor `index.html` vrátane ergonomického škálovania a akordeónu.
* GitHub Actions bot uloží zmenené súbory (`README.md`, `index.html`, `tree_cache.json`) späť do vetvy `main`.
* GitHub Pages do **1 minúty** automaticky nasadí aktualizovanú živú verziu stromu.
