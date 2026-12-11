# Commognition Dynamic Quine Tree — Záznam ladenia a kalibrácie (`TUNING.md`)

Chronologický log iterácií, v ktorých sa postupne odstraňovali technické, vizuálne a epistemické limity systému od prvotného prototypu po plne autonómny Quine pipeline.

~~~
[2026-12-08] Inicializácia cache & extrakcia (191 uzlov)
      │
      ▼
[2026-12-09] Ergonomická paginácia (CHUNK_SIZE = 10) + 2-úrovňový akordeón
      │
      ▼
[2026-12-10] Obídenie proxy cache (?nocache=) & živá validácia (článok Validácia)
~~~

---

## Tune 1: Obnova historickej mapy a odstránenie duplicity názvov (`2026-12-08`)
* **Problém:** Priame sťahovanie zo Substacku cez GitHub Actions vracalo `HTTP 403 Forbidden` (Cloudflare ochrana). Prvotný prehliadačový extraktor navyše čítal prvý tag `<h1>`, čím všetkým článkom priradil názov publikácie `Commognition`.
* **Riešenie:**
  * Extrakcia cez Chromium Console priamo na doméne `https://substack.com` s odstránením `<script>`/`<style>` elementov a exportom cez `copy(window.HOTOVY_JSON)` do `tree_cache.json`.
  * V `build_tree.py` prepojenie historických titulkov a ISO dátumov z `posts.csv` so sekciami uloženými v `tree_cache.json`.
* **Výsledok:** Obnovených všetkých 191 historických uzlov v 7 sekciách so skutočnými názvami a presným chronologickým radením.

---

## Tune 2: Ergonomická čitateľnosť a paginácia veľkých vetiev (`2026-12-09`)
* **Problém:** Pri rozkliknutí vetiev s vysokým počtom príspevkov (napr. `Prepájanie (52)` alebo `Slovník (38)`) auto-fit (`mm.fit()`) zmenšil písmo celého plátna na nečitateľnú veľkosť.
* **Riešenie:**
  * Zavedenie paginácie v `build_tree.py` (`CHUNK_SIZE = 10`): prvých 10 najnovších príspevkov každej sekcie sa vykreslí priamo, zvyšok sa rozdelí po 10 kusoch do zbalených očíslovaných podvetiev (`- 11–20 <!-- markmap: fold -->`).
  * Rozšírenie klientského akordeónu v `.github/workflows/quine.yml` na ľubovoľnú úroveň hĺbky (`clickedData.depth >= 1` s `30 ms` oneskorením pre DOM prepočet).
* **Výsledok:** Po kliknutí na ľubovoľnú sekciu alebo desiatku zostáva na obrazovke maximálne ~15 uzlov vo veľkom, čitateľnom písme.

---

## Tune 3: Prekonanie cache proxy a živá validácia pipeline (`2026-12-10`)
* **Problém:** Po publikovaní testovacieho článku `Validácia` v sekcii `Štruktúrovanie` sa strom neaktualizoval, pretože verejná proxy `https://rss2json.com` vracala starú kópiu feedu z vyrovnávacej pamäte a záložná heuristika nepoznala kľúčové slovo `validác`.
* **Riešenie:**
  * Do `build_tree.py` pridaný dynamický cache-busting parameter priamo do dopytovanej URL feedu (`?nocache={int(time.time())}`).
  * Rozšírenie funkcie `guess_section()` o explicitnú detekciu reťazca `Sekcia: <Názov>` v podnadpise/perexe článku a doplnenie kľúčových slov (`validác`).
* **Výsledok (Validácia):** Článok `Validácia` bol automaticky zachytený (`rss2json fresh OK`), zatriedený na 1. pozíciu pod `Štruktúrovanie (11)` a pôvodný 10. uzol (`Zužovanie`) sa korektne odsunul do zbaleného konára `11–11`.

---

## Tune 4: Sémantická kompilácia a paralelná extrakcia (`2026-12-10`)
* **Problém:** Externý AI agent nemal priamy prístup k nezaindexovaným podstránkam Substacku ani k lokálnym súborom.
* **Riešenie:** Lokálna dávková extrakcia exportovaných `.html` súborov z priečinka `posts/` v Ubuntu (`sed 's/<[^>]*>//g'`) po jednotlivých vetvách do čistých znalostných báz (`strukturovanie.txt`, `kalibracia.txt`, `testovanie.txt`).
* **Výsledok:** Paralelné prečítanie prvých 3 celých vetiev (54 článkov) a generovanie sémantických stromov vyššieho poschodia abstrakcie.
* (zastavené, lebo heuristika AI, ktoré nedokáže byť aktérom každodennosti nedáva zmysel)
