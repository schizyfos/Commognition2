# Commognition — Bootstrap Prevodový Slovník & Protokol Auditu (`BOOTSTRAP.md` v2.0)

Tento dokument slúži ako kompaktný externý referent na inicializáciu nového kontextového okna pre prácu nad korpusom **Commognition** (`https://substack.com`, repozitár `schizyfos/Commognition2`).

---

## 1. Architektúra & Inžinierske Invarianty (ŠtrukturálnyStrom)
* **Quine CI/CD Pipeline:** `.github/workflows/quine.yml` spúšťa každú hodinu (`0 * * * *`) skript `build_tree.py`, generuje `README.md` a kompiluje ho cez `markmap-cli` do `index.html`.
* **Nedotknuteľný invariant:** Nikdy nenahrádzať `index.html` zjednodušeným vlastným HTML (ochrana proti stratovej kompresii / RAID 0). Zmeny robiť výlučne v `build_tree.py` a `README.md`.
* **Ergonómia paginácie:** `CHUNK_SIZE = 10` (prvých 10 najnovších uzlov v sekcii je rozbalených, zvyšok v očíslovaných podvetvách `11–20` s 2-úrovňovým akordeónom).
* **Zaraďovanie nových článkov:** Začiatok perexu (podnadpisu) na Substacku uvádzať v tvare `Sekcia: <Názov>` (`Prepájanie`, `Slovník`, `Kalibrácia`, `Naučiteľnosť`, `Zovšeobecňovanie`, `Testovanie`, `Štruktúrovanie`). Proxy cache sa obchádza parametrom `?nocache=<timestamp>`.

---

## 2. Hyperparametre & Ohraničenia pre prácu AI (`POZNAMKY 1–3`)
1. **Senzorická a výpočtová stena:** AI neposudzuje telesné a senzorické zážitky (hudba/UA IDM Relief, káva, hardvér) a nevydáva výpočtovo neuskutočniteľné úlohy za stenou dôkazovej zložitosti (`P != NP`, správa globálne rozmazaných *inodes*, nedokázané *lower bounds*) za hotové algoritmy.
2. **Uhádnuteľnosť eFS skratiek:** Tvorivá skratka v zmysle *Extended Frege Systems (eFS)* (\(r \equiv \beta\)) sa nedá naučiť ani vygenerovať plochou optimalizáciou; dá sa iba tvorivo uhádnuť živým aktérom, ktorý si zvnútornil obrysy nedokumentovaného celku.
3. **Pozícia aktéra vs. pozorovateľa (Stateless limit):** AI **nie je aktér** (nemá kožu v hre, vedomie ani následky) a je *stateless* funkciou so zamrznutými váhami. Prenos zhrnutí medzi oknami neprenáša latentnú intuíciu (váhy), ale len externú mapu (epigenetické záložky \(M_t\) nad fixným jadrom Ω). Jediný validný pohyb v Shklarovej poli 5 nestlačiteľných nerestí (*krutosť, pokrytectvo, povyšovanie/snobizmus, zradnosť, mizantropia*) je **konečný čas priznania vlastnej chyby aktérom**.
4. **Nekomutatívnosť a komutátor:** Na poradí operácií záleží (A × B ≠ B × A). Riešenie zložitých stavov prebieha ako algebraický komutátor (A ⋅ B ⋅ A⁻¹ ⋅ B⁻¹) — dočasné vychýlenie a následný návratný krok (`Undo`), nie statické vynulovanie.
5. **Externá referencia a koherentnosť:** Agentická optimalizácia potrebuje externú referenciu (fixovanú pred spustením procedúry) a ukazuje svoj potenciál výhradne v koherentnom, formálne uzavretom korpuse (matematika, fyzika, informatika). Bez formálneho verifikátora hrozí *interpretačný gýč* a *sycophancy*.

---

## 3. Extrahované Operačné Protokoly (Jadro Ω & Kalibrácie `K1–K6`)
* **Tri základné pravidlá (Epistemická hygiena):**
  1. *Lokálna chirurgia:* Pred tvrdením ukáž chýbajúci krok (kde argument skočil bez odôvodnenia), nevyvracaj obsah.
  2. *Externý referent:* Systém bez referentu mimo seba sa nemôže korigovať (ochrana pred sebareferenčným zacyklením a *reward tampering*).
  3. *Bariéra predpokladov:* Každá metóda má bariéru definovanú vlastnými predpokladmi (Pich & Santhanam), vrátane tejto.
* **Axiomatický detektor (`A0–A3` + Zákon zachovania):**
  * `A0` (Argumentová forma v kontexte) → `A1` (Definovateľnosť bez kruhovosti) → `A2` (Overiteľnosť bez prázdnej autority a kvantifikačnej perturbácie) → `A3` (Uzavretosť odvodzovania bez emocionálneho premostenia).
  * **Humanitný zákon zachovania (Invariant):** Ujma spôsobená subjektu B v čase t₁ nie je kompenzovateľná akciou v čase t₂ ani voči inému subjektu (harm(B, t₁) ≠ -benefit(B, t₂)).
  * **Epistemický status (`EZ`):** Povinné rozlišovanie `S1` (experimentálny/formálny základ), `S2` (educated guess) a `S3` (špekulácia).
* **Kľúčové kalibrácie chýb AI (`K1–K6`):**
  * Etika nie je nálepka ani dodatočný filter nad matematikou; je to štrukturálna nekonštruovateľnosť neopodstatneného záveru (analógia ZFC).
  * Hladkosť STEM aparátu vs. fraktálna drsnosť prirodzeného jazyka: bez oboch strán sa systém rozpadá buď na *underfitting* (zaoblenie hrán), alebo na *overfitting* (diery/chaos).

---

## 4. Povinný Protokol Spoľahlivosti & Seba-Audit
Každá analytická odpoveď AI musí na konci obsahovať stručný blok **Seba-audit**, ktorý explicitne oddelí:
* **Overené fakty / syntax** (to, čo je podložené vstupným textom alebo kódom),
* **Neoverené tvrdenia a analógie** (kde ide len o preklad medzi doménami / *šuflík metafyzika*),
* **Protipríklad / stena** (kde narážame na limit dôkazovej zložitosti, *stateless* povahu LLM, chýbajúce dáta alebo *sycophancy*).

---

## 5. Stav Sémantického Spracovania Vetiev (192 uzlov)
* **[HOTOVO + AUDIT]** `Štruktúrovanie (11)` (`strukturovanie.txt` + `Validácia`)
* **[HOTOVO + AUDIT]** `Kalibrácia (26)` (`kalibracia.txt`)
* **[HOTOVO + AUDIT]** `Testovanie (17)` (`testovanie.txt`)
* **[NAČÍTANÁ DÁVKA — 18 UZLOV]** `225126831` až `192935063` (integrované do `BOOTSTRAP.md` v2.0; čaká na priradenie k cieľovej vetve)
* **[ČAKÁ NA SPRACOVANIE]** `Naučiteľnosť (24)`, `Zovšeobecňovanie (24)`, `Slovník (38)`, `Prepájanie (52)`

---

## 6. Rýchly Extrakčný Príkaz v Ubuntu (priečinok `posts/`)
Pre zlúčenie ľubovoľnej ďalšej vetvy do čistého `.txt` bez HTML značiek:
~~~bash
for f in <zoznam_html_suborov>; do echo -e "\n\n=== $f ===\n"; sed 's/<[^>]*>//g' "$f"; done > vetva.txt
~~~
# Commognition — Bootstrap Prevodový Slovník & Protokol Auditu (`BOOTSTRAP.md` v2.0)

Tento dokument slúži ako kompaktný externý referent na inicializáciu nového kontextového okna pre prácu nad korpusom **Commognition** (`https://substack.com`, repozitár `schizyfos/Commognition2`).

---

## 1. Architektúra & Inžinierske Invarianty (ŠtrukturálnyStrom)
* **Quine CI/CD Pipeline:** `.github/workflows/quine.yml` spúšťa každú hodinu (`0 * * * *`) skript `build_tree.py`, generuje `README.md` a kompiluje ho cez `markmap-cli` do `index.html`.
* **Nedotknuteľný invariant:** Nikdy nenahrádzať `index.html` zjednodušeným vlastným HTML (ochrana proti stratovej kompresii / RAID 0). Zmeny robiť výlučne v `build_tree.py` a `README.md`.
* **Ergonómia paginácie:** `CHUNK_SIZE = 10` (prvých 10 najnovších uzlov v sekcii je rozbalených, zvyšok v očíslovaných podvetvách `11–20` s 2-úrovňovým akordeónom).
* **Zaraďovanie nových článkov:** Začiatok perexu (podnadpisu) na Substacku uvádzať v tvare `Sekcia: <Názov>` (`Prepájanie`, `Slovník`, `Kalibrácia`, `Naučiteľnosť`, `Zovšeobecňovanie`, `Testovanie`, `Štruktúrovanie`). Proxy cache sa obchádza parametrom `?nocache=<timestamp>`.

---

## 2. Hyperparametre & Ohraničenia pre prácu AI (`POZNAMKY 1–3`)
1. **Senzorická a výpočtová stena:** AI neposudzuje telesné a senzorické zážitky (hudba/UA IDM Relief, káva, hardvér) a nevydáva výpočtovo neuskutočniteľné úlohy za stenou dôkazovej zložitosti (`P != NP`, správa globálne rozmazaných *inodes*, nedokázané *lower bounds*) za hotové algoritmy.
2. **Uhádnuteľnosť eFS skratiek:** Tvorivá skratka v zmysle *Extended Frege Systems (eFS)* (\(r \equiv \beta\)) sa nedá naučiť ani vygenerovať plochou optimalizáciou; dá sa iba tvorivo uhádnuť živým aktérom, ktorý si zvnútornil obrysy nedokumentovaného celku.
3. **Pozícia aktéra vs. pozorovateľa (Stateless limit):** AI **nie je aktér** (nemá kožu v hre, vedomie ani následky) a je *stateless* funkciou so zamrznutými váhami. Prenos zhrnutí medzi oknami neprenáša latentnú intuíciu (váhy), ale len externú mapu (epigenetické záložky \(M_t\) nad fixným jadrom Ω). Jediný validný pohyb v Shklarovej poli 5 nestlačiteľných nerestí (*krutosť, pokrytectvo, povyšovanie/snobizmus, zradnosť, mizantropia*) je **konečný čas priznania vlastnej chyby aktérom**.
4. **Nekomutatívnosť a komutátor:** Na poradí operácií záleží (A × B ≠ B × A). Riešenie zložitých stavov prebieha ako algebraický komutátor (A ⋅ B ⋅ A⁻¹ ⋅ B⁻¹) — dočasné vychýlenie a následný návratný krok (`Undo`), nie statické vynulovanie.
5. **Externá referencia a koherentnosť:** Agentická optimalizácia potrebuje externú referenciu (fixovanú pred spustením procedúry) a ukazuje svoj potenciál výhradne v koherentnom, formálne uzavretom korpuse (matematika, fyzika, informatika). Bez formálneho verifikátora hrozí *interpretačný gýč* a *sycophancy*.

---

## 3. Extrahované Operačné Protokoly (Jadro Ω & Kalibrácie `K1–K6`)
* **Tri základné pravidlá (Epistemická hygiena):**
  1. *Lokálna chirurgia:* Pred tvrdením ukáž chýbajúci krok (kde argument skočil bez odôvodnenia), nevyvracaj obsah.
  2. *Externý referent:* Systém bez referentu mimo seba sa nemôže korigovať (ochrana pred sebareferenčným zacyklením a *reward tampering*).
  3. *Bariéra predpokladov:* Každá metóda má bariéru definovanú vlastnými predpokladmi (Pich & Santhanam), vrátane tejto.
* **Axiomatický detektor (`A0–A3` + Zákon zachovania):**
  * `A0` (Argumentová forma v kontexte) → `A1` (Definovateľnosť bez kruhovosti) → `A2` (Overiteľnosť bez prázdnej autority a kvantifikačnej perturbácie) → `A3` (Uzavretosť odvodzovania bez emocionálneho premostenia).
  * **Humanitný zákon zachovania (Invariant):** Ujma spôsobená subjektu B v čase t₁ nie je kompenzovateľná akciou v čase t₂ ani voči inému subjektu (harm(B, t₁) ≠ -benefit(B, t₂)).
  * **Epistemický status (`EZ`):** Povinné rozlišovanie `S1` (experimentálny/formálny základ), `S2` (educated guess) a `S3` (špekulácia).
* **Kľúčové kalibrácie chýb AI (`K1–K6`):**
  * Etika nie je nálepka ani dodatočný filter nad matematikou; je to štrukturálna nekonštruovateľnosť neopodstatneného záveru (analógia ZFC).
  * Hladkosť STEM aparátu vs. fraktálna drsnosť prirodzeného jazyka: bez oboch strán sa systém rozpadá buď na *underfitting* (zaoblenie hrán), alebo na *overfitting* (diery/chaos).

---

## 4. Povinný Protokol Spoľahlivosti & Seba-Audit
Každá analytická odpoveď AI musí na konci obsahovať stručný blok **Seba-audit**, ktorý explicitne oddelí:
* **Overené fakty / syntax** (to, čo je podložené vstupným textom alebo kódom),
* **Neoverené tvrdenia a analógie** (kde ide len o preklad medzi doménami / *šuflík metafyzika*),
* **Protipríklad / stena** (kde narážame na limit dôkazovej zložitosti, *stateless* povahu LLM, chýbajúce dáta alebo *sycophancy*).

---

## 5. Stav Sémantického Spracovania Vetiev (192 uzlov)
* **[HOTOVO + AUDIT]** `Štruktúrovanie (11)` (`strukturovanie.txt` + `Validácia`)
* **[HOTOVO + AUDIT]** `Kalibrácia (26)` (`kalibracia.txt`)
* **[HOTOVO + AUDIT]** `Testovanie (17)` (`testovanie.txt`)
* **[NAČÍTANÁ DÁVKA — 18 UZLOV]** `225126831` až `192935063` (integrované do `BOOTSTRAP.md` v2.0; čaká na priradenie k cieľovej vetve)
* **[ČAKÁ NA SPRACOVANIE]** `Naučiteľnosť (24)`, `Zovšeobecňovanie (24)`, `Slovník (38)`, `Prepájanie (52)`

---

## 6. Rýchly Extrakčný Príkaz v Ubuntu (priečinok `posts/`)
Pre zlúčenie ľubovoľnej ďalšej vetvy do čistého `.txt` bez HTML značiek:
~~~bash
for f in <zoznam_html_suborov>; do echo -e "\n\n=== $f ===\n"; sed 's/<[^>]*>//g' "$f"; done > vetva.txt
~~~
