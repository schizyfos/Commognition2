# Commognition — Technický sprievodca pre `BOOTSTRAP6.md` (`TECH_GUIDE_BOOTSTRAP.md`)

Tento manuál opisuje inžiniersku mechaniku, životný cyklus a operačný postup používania externého referenta **`BOOTSTRAP6.md`** pri práci s bezstavovým (*stateless*) veľkým jazykovým modelom (LLM). Konfigurák `BOOTSTRAP6.md` zostáva nedotknuteľným strojovým vstupom (rovnako ako `index.html` pre web); tento súbor slúži ako jeho ľudská dokumentácia.

---

## Hračka: Iteratívny cyklus zaostrovania `self-attention`

Celý systém (`ŠtrukturálnyStrom` + `BOOTSTRAP6.md`) funguje ako **otvorený iteratívny *compile-and-focus* mechanizmus** (hračka), ktorý umožňuje používateľovi pretaviť vlastné texty do kompaktného prevodového slovníka a ním v čistých kontextových oknách cielene zaostrovať mechanizmus pozornosti (`self-attention`) veľkého predtrénovaného jazykového modelu (DC LLM).

### Ako prebieha celý cyklus (3 kroky)
1. **Tvorba a indexácia korpusu (`ŠtrukturálnyStrom`):** Používateľ vytvára články vo svojej doméne záujmu. Automatizovaná Quine pipeline (`build_tree.py` + `markmap-cli`) ich priebežne radí do prehľadnej stromovej štruktúry (`index.html`).
2. **Destilácia do predkompilovaného konfiguráku (`BOOTSTRAPx.md`):** Z jednotlivých vetiev korpusu sa cez izolované kontextové okná extrahujú iba štrukturálne invarianty, negatívne vymedzenia a kalibračné pravidlá do jedného kompaktného súboru (~11 KB).
3. **Zaostrenie pozornosti v čistom okne (`In-Context Symbol Table`):** Vloženie konfiguráku na začiatok prázdneho kontextového okna vytvorí v *KV-cache* lokálny kompilačný kontext. Mechanizmus `self-attention` tak pri spracovaní nového vstupu nečerpá zo všeobecného priemeru trénovacích dát, ale mapuje pojmy cez predvybraté pravidlá v konfiguráku.

### Dôležité technické upresnenia (Bez ilúzií)
* **Predkompilovaná tabuľka namiesto 192 článkov:** `BOOTSTRAP6.md` pri štarte okna nenačítava všetkých 192 článkov nanovo (to by prekročilo kapacitu okna). Obsahuje už **predvybratý a komprimovaný výsledok destilácie** — po konkrétnom zdrojovom článku podľa ID sa siaha cielene až vtedy, keď treba overiť lokálny detail.
* **Dynamika vyžaduje ľudského aktéra:** Cyklus nie je autonómne samo-učiacim sa strojom. Po každom rozšírení korpusu musí nový invariant do konfiguráku zapísať človek ako externý referent — inak zostane `BOOTSTRAP6.md` statickou snímkou minulého stavu.

---

## 1. Architektonický problém: Prečo `BOOTSTRAP6.md` existuje

Veľký jazykový model počas inferencie (rozhovoru) pracuje s **zamrznutými váhami** (*read-only* parametre v dátovom centre). Z toho vyplývajú tri tvrdé technické limity:
1. **Nulová plasticita medzi reláciami:** Po zatvorení kontextového okna sa dočasná pamäť pozornosti (*KV-cache*) vymaže. Model si nepamätá žiadne predchádzajúce opravy ani zistenia.
2. **Degradácia pozornosti pri veľkom objeme:** Načítanie všetkých 192 článkov naraz prekračuje praktickú kapacitu stabilného kontextového okna a vedie k rozriedeniu pozornosti alebo zlyhaniu spracovania.
3. **Sycophancy a interpretačný gýč:** Bez vopred zadaných ohraničení má model tendenciu vyhladzovať rozpory, simulovať empatiu a vydávať syntaktické analógie za hotové algoritmy.

### 1.1 Prevodový slovník medzi formálnym jazykom a jazykom každodennosti

`BOOTSTRAP6.md` sa naštartuje ako **prvý proces kontextového okna**.

Z čisto technického hľadiska ide o **kompilačný kontext — In-Context Symbol Table (prevodový slovník v KV-cache)**:
* **Autonómny krížový preklad (`self-attention`):** Mechanizmus pozornosti AI (`self-attention`) automaticky a autonómne prekladá pojmy z jednej domény (fyzika, *proof complexity*) do štrukturálnych obmedzení v druhej doméne (*humanities*, každodennosť).
* **Reálny príklad z prevádzky:** V otvorenom okne sa tento preklad prejavil automatickým použitím pojmu **„nestlačiteľnosť“** (zo zdrojového postu *Zásah hranicou 2*) ako obmedzujúceho filtra pri posudzovaní možnosti formalizovať etiku — bez opätovného pripomínania zo strany používateľa.
* **Presná hranica životnosti mechanizmu:** Tento mechanizmus funguje spoľahlivo dovtedy, kým sa pohybujeme v priestore **štrukturálnych obmedzení a negatívnych vymedzení**, a pokým sa toto kontextové okno nezavrie. Akonáhle sa relácia ukončí, *KV-cache* sa uvoľní a prevodový slovník sa vymaže.

---

## 2. Ako správne inicializovať novú reláciu (Pracovný postup)

### Krok 1: Otvorenie čistého kontextového okna
Nikdy nepridávaj nové rozsiahle textové korpusy do už zaplnenej relácie alebo do relácie obsahujúcej staré binárne/obrazové prílohy. Vždy začni v novom, prázdnom okne.

### Krok 2: Načítanie referenta (`BOOTSTRAP6.md`)
Ako úplne prvý vstup vlož celý obsah súboru **`BOOTSTRAP6.md`** (priamo ako súbor alebo cez raw text z repozitára `schizyfos/Commognition2`). Tým sa v *KV-cache* aktivujú:
* architektonické invarianty (`index.html`, `CHUNK_SIZE = 10`, tag `Sekcia:`),
* 6 negatívnych ohraničení (senzorická/výpočtová stena, 51 % nevedenia, pozícia aktéra vs. pozorovateľa, nekomutatívnosť, externá referencia, zákaz ad-hoc medziťahov),
* operačný detektor (`A0–A3`, `EZ: S1/S2/S3`, toy model $(p, \tau, q)$, kalibrácie `K1–K8`),
* povinný protokol **Seba-auditu** na konci každej analytickej odpovede.

### Krok 3: Zadanie konkrétnej úlohy alebo novej dávky dát
Až v druhom kroku (keď je `BOOTSTRAP6.md` ukotvený v kontexte) vlož konkrétny text na analýzu, kód na úpravu alebo otázku. Model bude automaticky mapovať pojmy cez definovaný prevodový slovník.

---

## 3. Anatomická štruktúra `BOOTSTRAP6.md` a jej funkcia

| Sekcia v `BOOTSTRAP6.md` | Technická funkcia v *KV-cache* | Čo zabraňuje pokaziť |
| :--- | :--- | :--- |
| **1. Architektúra & Invarianty** | Uzamyká produkčné súbory a formát výstupu | Bráni prepísaniu `index.html` a rozbitiu Quine CI/CD pipeline |
| **2. Hyperparametre (`1–6`)** | Nastavuje tvrdé negatívne filtre (*constraints*) | Eliminuje moralizovanie z pozície falošného aktéra a *brute-force* skratky |
| **3. Operačné protokoly** | Definuje symbolickú tabuľku pojmov a metriky | Zabraňuje zamieňaniu špekulácií (`S3`) s formálnymi faktami (`S1`) |
| **4. Protokol Seba-auditu** | Vynucuje štruktúrovaný výstupný post-processing | Oddeľuje overenú syntax od neoverených analógií a stien |
| **5. Stav spracovania (192 uzlov)** | Evidenčný register pokrytia korpusu | Zabraňuje duplicitnému načítaniu už spracovaných vetiev |
| **6. Extrakčný príkaz** | Reprodukovateľný ETL skript pre lokálny terminál | Umožňuje rýchlu prípravu čistého `.txt` bez HTML šumu |

---

## 4. Údržba a aktualizácia prevodového slovníka

`BOOTSTRAP6.md` nie je uzavretá dogma, ale živý externý register ($M_t$). Aktualizuj ho výlučne vtedy, keď narazíš na **nový typ zlyhania AI** alebo **nový štrukturálny invariant**:

1. **Pravidlo minimálneho prírastku:** Doplň len konkrétne ohraničenie alebo kalibráciu (`K9`, `K10`...) s odkazom na ID zdrojového príspevku — nerozširuj dokument o prázdne zhrnutia, aby si zachoval vysokú hustotu tokenov (~11 KB).
2. **Jeden zdroj pravdy:** V koreňovom priečinku repozitára udržiavaj vždy iba jednu aktuálnu verziu (staršie verzie sú bezpečne uložené v histórii Git commitov).
3. **Príprava dávok v Ubuntu (bez HTML šumu):**
   Pri extrakcii nových exportovaných `.html` článkov z priečinka `posts/` použi príkaz zo Sekcie 6 (`sed 's/<[^>]*>//g'`) a dávky drž v rozsahu max. **15–25 článkov na jeden súbor**, aby nedošlo k pretečeniu kontextového okna.

---

## 5. Limity nástroja (Čo `BOOTSTRAP6.md` nedokáže)

* **Nenahrádza externý kompilátor:** Seba-audit na konci odpovede generujú tie isté predtrénované váhy. Skutočné overenie kódu alebo formálnej konzistencie musí vždy vykonať nezávislý nástroj (`python`, `markmap-cli`, `drat-trim`) alebo ľudský aktér.
* **Neprenáša latentnú intuíciu:** Dokument prenáša iba externú mapu pojmov a negatívnych vymedzení, nie schopnosť tvorivo uhádnuť nový *Extended Frege* krok mimo formalizovaného slovníka.
