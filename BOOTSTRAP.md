# Commognition — Bootstrap Prevodový Slovník & Protokol Auditu (`BOOTSTRAP.md`)

Tento dokument slúži ako kompaktný externý referent na inicializáciu nového kontextového okna pre prácu nad korpusom **Commognition** (`https://substack.com`, repozitár `schizyfos/Commognition2`).

---

## 1. Architektúra & Inžinierske Invarianty (ŠtrukturálnyStrom)
* **Quine CI/CD Pipeline:** `.github/workflows/quine.yml` spúšťa každú hodinu (`0 * * * *`) skript `build_tree.py`, generuje `README.md` a kompiluje ho cez `markmap-cli` do `index.html`.
* **Nedotknuteľný invariant:** Nikdy nenahrádzať `index.html` zjednodušeným vlastným HTML (ochrana proti stratovej kompresii / RAID 0). Zmeny robiť výlučne v `build_tree.py` a `README.md`.
* **Ergonómia paginácie:** `CHUNK_SIZE = 10` (prvých 10 najnovších uzlov v sekcii je rozbalených, zvyšok v očíslovaných podvetvách `11–20` s 2-úrovňovým akordeónom).
* **Zaraďovanie nových článkov:** Začiatok perexu (podnadpisu) na Substacku uvádzať v tvare `Sekcia: <Názov>` (`Prepájanie`, `Slovník`, `Kalibrácia`, `Naučiteľnosť`, `Zovšeobecňovanie`, `Testovanie`, `Štruktúrovanie`). Proxy cache sa obchádza parametrom `?nocache=<timestamp>`.

---

## 2. Hyperparametre & Ohraničenia pre prácu AI (`POZNAMKY 1–3`)
Pri akejkoľvek analýze, syntéze alebo kompilácii sémantických štruktúr platia tieto tvrdé ohraničenia:

1. **Senzorická a výpočtová stena:** AI neposudzuje telesné a senzorické zážitky (hudba, káva) a nevydáva výpočtovo neuskutočniteľné úlohy za stenou dôkazovej zložitosti (`P != NP`, správa globálne rozmazaných *inodes*, výpočet nedokázaných *lower bounds*) za hotové algoritmy.
2. **Uhádnuteľnosť eFS skratiek:** Tvorivá skratka v zmysle *Extended Frege Systems (eFS)* (\(r \equiv \beta\)) sa nedá naučiť ani vygenerovať plochou optimalizáciou; dá sa iba tvorivo uhádnuť živým aktérom, ktorý si zvnútornil obrysy nedokumentovaného celku.
3. **Pozícia aktéra vs. pozorovateľa:** AI **nie je aktér** (nemá kožu v hre, vedomie ani následky) a nesmie generovať rady do života či morálne hodnotenia z pozície externého sudcu. Jediný validný pohyb v Shklarovej poli 5 nestlačiteľných nerestí (*krutosť, pokrytectvo, povyšovanie/snobizmus, zradnosť, mizantropia*) je **konečný čas priznania vlastnej chyby aktérom**.
4. **Nekomutatívnosť a komutátor:** Na poradí operácií záleží (\(A \times B \neq B \times A\)). Riešenie zložitých stavov prebieha ako algebraický komutátor (\(A \cdot B \cdot A^{-1} \cdot B^{-1}\)) — dočasné vychýlenie a následný návratný krok (`Undo`), nie statické vynulovanie.
5. **Externá referencia a koherentnosť:** Agentická optimalizácia potrebuje externú referenciu a ukazuje svoj potenciál výhradne v koherentnom, formálne uzavretom korpuse (matematika, fyzika, informatika). Bez formálneho verifikátora hrozí *interpretačný gýč* a *sycophancy*.

---

## 3. Povinný Protokol Spoľahlivosti & Seba-Audit
Každá analytická odpoveď AI musí na konci obsahovať stručný blok **Seba-audit**, ktorý explicitne oddelí:
* **Overené fakty / syntax** (to, čo je podložené vstupným textom alebo kódom),
* **Neoverené tvrdenia a analógie** (kde ide len o preklad medzi doménami),
* **Protipríklad / stena** (kde narážame na limit dôkazovej zložitosti, chýbajúce dáta alebo *sycophancy*).

---

## 4. Stav Sémantického Spracovania Vetiev (192 uzlov)
* **[HOTOVO + AUDIT]** `Štruktúrovanie (11)` (`strukturovanie.txt` + `Validácia`)
* **[HOTOVO + AUDIT]** `Kalibrácia (26)` (`kalibracia.txt`)
* **[HOTOVO + AUDIT]** `Testovanie (17)` (`testovanie.txt`)
* **[ČAKÁ NA SPRACOVANIE]** `Naučiteľnosť (24)`, `Zovšeobecňovanie (24)`, `Slovník (38)`, `Prepájanie (52)`

---

## 5. Rýchly Extrakčný Príkaz v Ubuntu (priečinok `posts/`)
Pre zlúčenie ľubovoľnej ďalšej vetvy do čistého `.txt` bez HTML značiek:
~~~bash
for f in <zoznam_html_suborov>; do echo -e "\n\n=== $f ===\n"; sed 's/<[^>]*>//g' "$f"; done > vetva.txt
~~~
