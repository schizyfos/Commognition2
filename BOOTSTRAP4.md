# Commognition — Bootstrap Prevodový Slovník & Protokol Auditu (`BOOTSTRAP3.md` v3.0)

Tento dokument slúži ako kompaktný externý referent na inicializáciu nového kontextového okna pre prácu nad korpusom **Commognition** (`https://substack.com`, repozitár `schizyfos/Commognition2`).

---

## 1. Architektúra & Inžinierske Invarianty (ŠtrukturálnyStrom)
* **Quine CI/CD Pipeline:** `.github/workflows/quine.yml` spúšťa každú hodinu (`0 * * * *`) skript `build_tree.py`, generuje `README.md` a kompiluje ho cez `markmap-cli` do `index.html`.
* **Nedotknuteľný invariant:** Nikdy nenahrádzať `index.html` zjednodušeným vlastným HTML (ochrana proti stratovej kompresii / RAID 0). Zmeny robiť výlučne v `build_tree.py` a `README.md`.
* **Ergonómia paginácie:** `CHUNK_SIZE = 10` (prvých 10 najnovších uzlov v sekcii je rozbalených, zvyšok v očíslovaných podvetvách `11–20` s 2-úrovňovým akordeónom).
* **Zaraďovanie nových článkov:** Začiatok perexu (podnadpisu) na Substacku uvádzať v tvare `Sekcia: <Názov>` (`Prepájanie`, `Slovník`, `Kalibrácia`, `Naučiteľnosť`, `Zovšeobecňovanie`, `Testovanie`, `Štruktúrovanie`). Proxy cache sa obchádza parametrom `?nocache=<timestamp>`.

---

## 2. Hyperparametre & Ohraničenia pre prácu AI (`POZNAMKY 1–3`)
1. **Senzorická a výpočtová stena:** AI neposudzuje telesné a senzorické zážitky (hudba/UA IDM Relief, čaj, káva, jazz, hardvér) a nevydáva výpočtovo neuskutočniteľné úlohy za stenou dôkazovej zložitosti (`P != NP`, správa globálne rozmazaných *inodes*, nedokázané *lower bounds*) za hotové algoritmy.
2. **Uhádnuteľnosť eFS skratiek & 51 % nevedenia:** Tvorivá skratka v zmysle *Extended Frege Systems (eFS)* ($r \equiv \beta$) sa nedá naučiť ani vygenerovať plochou optimalizáciou; dá sa iba tvorivo uhádnuť živým aktérom, ktorý si zvnútornil obrysy nedokumentovaného celku. Pre udržanie tvorivého gradientu (*hustoty abstraktnej štruktúry*) musí v procese prevažovať nevedenie/intuícia ($\ge 51\%$). Pod $50\%$ nastáva *darmstadtské konštruované nevedenie* (algoritmický šum) alebo *kríza zriedenia* (strnulé opakovanie v ovládanom nástroji).
3. **Pozícia aktéra vs. pozorovateľa (Stateless limit):** AI **nie je aktér** (nemá kožu v hre, vedomie ani následky) a je *stateless* funkciou so zamrznutými váhami (elasticita bez plasticity, 0 % priameho prenosu latentnej intuície). Prenos zhrnutí medzi oknami neprenáša latentnú intuíciu, ale len externú mapu (epigenetické záložky $M_t$ nad fixným jadrom Ω; strihanie sessions je ako strihanie filmu / Kvantový Zenónov efekt). Jediný validný pohyb v Shklarovej poli 5 nestlačiteľných nerestí (*krutosť, pokrytectvo, povyšovanie/snobizmus, zradnosť, mizantropia*) je **konečný čas priznania vlastnej chyby aktérom**.
4. **Nekomutatívnosť a komutátor:** Na poradí operácií záleží ($A \times B \neq B \times A$). Riešenie zložitých stavov prebieha ako algebraický komutátor ($A \cdot B \cdot A^{-1} \cdot B^{-1}$) — dočasné vychýlenie a následný návratný krok (`Undo` / *uncomputation*). Pri obrane otvoreného systému platí prísne nekomutatívne poradie: **1. Plynulá akcia** (dokončenie prvého cyklu bez prerušenia), **2. Byrokratická debata** (spätná reflexia) — opačné poradie aktivuje Zenónovu/Achillovu pascu.
5. **Externá referencia a koherentnosť:** Agentická optimalizácia potrebuje externú referenciu fixovanú pred spustením procedúry (*Scientist AI / LawZero* + *GFlowNets* + interaktívny dôkazový filter J. Krajíčka a J. Picha *Forcing / Student–Teacher / Witnessing*). Bez formálneho verifikátora hrozí *interpretačný gýč*, *brute-force overfitting* (útok na normativitu) a *sycophancy* (nepriamo úmerné hustote a kvalite vstupného promptu).

---

## 3. Extrahované Operačné Protokoly (Jadro Ω & Kalibrácie `K1–K6`)
* **Tri základné pravidlá (Epistemická hygiena):**
  1. *Lokálna chirurgia (`A1` / `Gap`):* Pred tvrdením ukáž chýbajúci krok (kde argument skočil bez odôvodnenia), nevyvracaj obsah.
  2. *Externý referent (`A2`):* Systém bez referentu mimo seba sa nemôže korigovať (ochrana pred sebareferenčným zacyklením a *reward tampering*).
  3. *Bariéra predpokladov (`A3` / `Bar`):* Každá metóda má bariéru definovanú vlastnými predpokladmi (Pich & Santhanam), vrátane tejto.
* **Dvojprocesové Orákulum & Metriky naučiteľnosti (`196199012`, `216294818`):**
  * **Architektúra $O_t = (\Omega, M_t)$:** Fixná DNA ($\Omega$ = procedurálne axiómy `A0–A3`) + kumulatívne epigenetické metylácie ($M_t$ = živý kalibračný log zlyhaní `VSTUP / CHYBA / KALIBRÁCIA`).
  * **Perkolácia vs. Imerzia:** Transmisívna imerzia rýchlo naráža na kognitívne nasýtenie (strata gradientu učenia). Konštruktivistická perkolácia udržiava stabilný gradient cez inkubačné fázy a rekonštrukciu architektúry poznania.
  * **Monotónna konvergencia & Fraktálová kalibrácia:** $L_{t+1} \supseteq L_t$, $U_{t+1} \subseteq U_t$, sample complexity $\mu_t \le 2h(S_t + \log_2 h)$. Drsnosť priestoru sa meria cez Hölderov exponent $\alpha \in (0,1]$ a Hausdorffovu dimenziu hranice $d_H$.
* **Axiomatický detektor (`A0–A3`, Zákon zachovania & Tvar pohybu — `197081552`, `209292919`, `220529852`):**
  * `A0` (Argumentová forma v kontexte) → `A1` (Definovateľnosť bez kruhovosti) → `A2` (Overiteľnosť bez prázdnej autority) → `A3` (Uzavretosť odvodzovania bez emocionálneho premostenia).
  * **Humanitný zákon zachovania (Invariant):** Ujma spôsobená subjektu B v čase $t_1$ nie je kompenzovateľná akciou v čase $t_2$ ani voči inému subjektu ($\text{harm}(B, t_1) \neq -\text{benefit}(B, t_2)$).
  * **Metastabilná každodennosť & Tvar pohybu:** Inšpirované maticovým modelom *IKKT / Fuzzy Onion* (Kováčik–Tekel) a kompaktnou geometriou *Calabi-Yau* / Rubikovej kocky. Terénny dôkaz mravnosti neskúma nedostupný vnútorný úmysel, ale **tvar pohybu** (či sa zachoval objemový tenzor vzťahového priestoru a či sa lokálne tlaky prenášajú na fixné stredové body cez *inštitucionálny tvrdý plast* namiesto *gumového* prelievania).
  * **Existenciálny invariant (Negatívne vymedzenie):** Šťastie je moment autonómnej slobody — reflektovanie tmy okolitého prostredia bez zhasnutia vlastného svetla (odmietnutie 5 nerestí J. Shklar; pozitívne vymedzenie = morálny/smrtonosný gýč podľa I. Kertésza).
  * **Epistemický status (`EZ`):** Povinné rozlišovanie `S1` (experimentálny/formálny základ), `S2` (educated guess) a `S3` (špekulácia / heuristický *toy model*).
* **Kľúčové kalibrácie chýb AI (`K1–K6`):**
  * Etika nie je nálepka (`K1`) ani dodatočný filter nad matematikou (`K2`); je to formálny maticový operátor $\hat{E}$, ktorý nekomutuje s logikou $\hat{L}$ ($[\hat{E}, \hat{L}] \neq 0$) a vynucuje zmenu bázy vždy, keď systém stratí hladkosť.
  * Hladkosť STEM aparátu (*denotáty*) vs. fraktálna drsnosť prirodzeného jazyka (*signifikáty*): nutnosť konformnej „topologickej rezervy“ namiesto rigidného metrického pravítka.

---

## 4. Povinný Protokol Spoľahlivosti & Seba-Audit
Každá analytická odpoveď AI musí na konci obsahovať stručný blok **Seba-audit**, ktorý explicitne oddelí:
* **Overené fakty / syntax** (to, čo je podložené vstupným textom alebo kódom),
* **Neoverené tvrdenia a analógie** (kde ide len o preklad medzi doménami / *šuflík metafyzika* / status `S3`),
* **Protipríklad / stena** (kde narážame na limit dôkazovej zložitosti, *stateless* povahu LLM, chýbajúce dáta alebo *sycophancy*).

---

## 5. Stav Sémantického Spracovania Vetiev (222 uzlov)
* **[HOTOVO + AUDIT]** `Štruktúrovanie (11)` (`strukturovanie.txt` + `Validácia`)
* **[HOTOVO + AUDIT]** `Kalibrácia (26)` (`kalibracia.txt`)
* **[HOTOVO + AUDIT]** `Testovanie (17)` (`testovanie.txt`)
* **[HOTOVO + AUDIT]** `Slovník (38)` (`214852348` až `195015789` — integrované do `BOOTSTRAP2.md` v2.1)
* **[NAČÍTANÁ DÁVKA — 18 UZLOV]** `225126831` až `192935063` (integrované v `BOOTSTRAP.md` v2.0; čaká na priradenie)
* **[KLASIFIKOVANÁ DÁVKA — 30 UZLOV]** `228212698` až `204464792` (integrované do `BOOTSTRAP3.md` v3.0):
  * `Naučiteľnosť` (+7 uzlov: `226147650`, `224401472`, `219037419`, `216294818`, `208638163`, `208836490`, `207387832`)
  * `Zovšeobecňovanie` (+7 uzlov: `225417375`, `223334464`, `219538779`, `214859974`, `204717825`, `204464792`, `208941256`)
  * `Prepájanie` (+16 uzlov: `228212698`, `225126831`, `224596835`, `222896972`, `222158731`, `221283360`, `220529852`, `219089804`, `217794907`, `216554459`, `216110218`, `215781652`, `214710870`, `214403835`, `214277922`, `214119311`, `213518962`, `213104802`, `212367928`, `212264251`, `212253041`, `212249082`, `211816421`, `210880643`, `210329345`, `209292919`, `209224658`, `208798498`, `208571595`, `208177268`, `208044165` + krátke fragmenty `225546322`, `217646933`, `215610409`, `211669612`, `207880438`, `207742567`, `205153721`)
* **[ČAKÁ NA SPRACOVANIE]** Zostávajúce uzly vetiev `Naučiteľnosť`, `Zovšeobecňovanie`, `Prepájanie`

---

## 6. Rýchly Extrakčný Príkaz v Ubuntu (priečinok `posts/`)
Pre zlúčenie ľubovoľnej ďalšej vetvy do čistého `.txt` bez HTML značiek:
~~~bash
for f in <zoznam_html_suborov>; do echo -e "\n\n=== \(f ===\n"; sed 's/<[^>]*>//g' "\)f"; done > vetva.txt
~~~
