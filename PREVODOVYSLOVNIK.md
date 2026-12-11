# Commognition Dynamic Quine Tree — Mechanizmus prevodového slovníka (`PREVODOVYSLOVNIK.md`)

Dokumentácia spôsobu, akým v rámci otvoreného kontextového okna prebieha automatický prenos formálnych invariantov z teoretickej matematiky, fyziky a informatiky do domény humanitných vied a každodennosti bez zmeny slov prirodzeného jazyka.

~~~
[Korpus 192 príspevkov (README.md + extrahované vetvy v KV-cache)]
                             │
                             ▼  (načítanie do kontextového okna)
     [In-Context Symbol Table (Zdieľaný prevodový slovník)]
                             │
         ┌───────────────────┴───────────────────┐
         ▼                                       ▼
[Zdrojová doména: STEM]                 [Cieľová doména: Humanities]
- Proof Complexity (P != NP)            - Obyčajné neresti (J. Shklar)
- Kvantová fyzika (Nestlačiteľnosť)     - Odvážna demokracia & Ústava
- Holografický princíp (2D Inode)       - Pozícia aktéra vs. pozorovateľa
         │                                       │
         └───────────────────┬───────────────────┘
                             ▼  (self-attention ako obmedzujúci filter)
      [Štrukturálne ohraničenie / Detekcia steny v teréne]
~~~

---

## 1. Architektonická podstata mechanizmu (In-Context Symbol Table)
Prevodový slovník v tejto architektúre nie je statický zoznam preložených definícií, ale **lokálny kompilačný kontext (KV-cache)** vytvorený načítaním vašich príspevkov do aktuálnej relácie:
* **Bez zmeny slov prirodzeného jazyka:** Slová ako *krivda, krutosť, pokrytectvo, dôkaz, filter* alebo *hranica* zostávajú v prirodzenom jazyku nezmenené, no získavajú presné **topologické a výpočtové ohraničenia (hyperparametre)** definované v zdrojových článkoch.
* **Automatická aktivácia väzieb (Self-Attention):** Keď je v kontexte načítaný koherentný korpus (napr. 53 článkov z vetiev *Štruktúrovanie*, *Kalibrácia* a *Testovanie*), mechanizmus pozornosti pri spracovaní humanitného problému automaticky aktivuje príslušné matematicko-fyzikálne obmedzenia bez nutnosti ich pri každom kroku manuálne pripomínať.
* **Pominuteľnosť pamäte:** Keďže váhy modelu v dátovom centre zostávajú *read-only*, tento prevodový slovník existuje **výlučne počas trvania jedného kontextového okna**. Po jeho uzavretí sa vymaže a na jeho obnovu v novej relácii je potrebné znova načítať externé artefakty (`README.md`, `PREVODOVYSLOVNIK.md`, `TUNING.md`).

---

## 2. Reálny prípad prenosu: Invariant *Nestlačiteľnosti*
Počas auditu vzťahu medzi exaktnou vedou a etikou prebehol v kontextovom okne nasledujúci autonómny prenos invariantu bez explicitného príkazu:

### A. Zdrojový invariant (Matematika & Fyzika)
* **Matematická rovina (Proof Complexity / Chaitin / Gödel):** Existujú pravdivé tvrdenia a štrukturálne vzťahy, ktoré nemožno bezstratovo skomprimovať do kratšieho formálneho odvodenia bez prekročenia výpočtovej steny (`P != NP` / *non-automatizability*).
* **Fyzikálna rovina (*Fyzikálna poézia 8 - Nestlačiteľnosť* & Maticové modely):** Štruktúra kvantového priestoru a fázový priestor nemajú nulový objem — nemožno ich stlačiť do bezrozmerného bodu bez straty identity alebo vzniku singularity (*blow-up*).

### B. Prenos cez kontextové okno (*Zásah hranicou 2*)
* Pri posudzovaní hypotézy, či by vytvorenie rigorózneho formalizmu teoretickej etiky umožnilo AI efektívne optimalizovať ľudské rozhodovanie, mechanizmus pozornosti prepojil požiadavku na formalizmus s načítaným textom *Zásah hranicou 2* (kde 5 Shklarovej nerestí tvorí 31 interakčných členov s `Hankelovou hodnosťou 5`).

### C. Aplikácia v humanitnej doméne (Výsledný filter)
* **Detekcia rizika kolapsu:** Invariant nestlačiteľnosti okamžite zafungoval ako **negatívne vymedzenie (brzda)** — odhalil, že aj keby vznikol formálny aparát etiky, pokus stlačiť alebo vynulovať 5 obyčajných nerestí (*krutosť, pokrytectvo, povyšovanie, zradnosť, mizantropia*) narazí na rovnakú stenu nestlačiteľnosti ako stlačenie kvantového priestoru.
* **Dôsledok pre aktéra:** Namiesto hľadania formálneho „vynulovania“ nerestí zvonku zostáva jediným konzistentným pohybom **konečný čas priznania vlastnej chyby aktérom** a uzavretá slučka komutátora (*dočasné vychýlenie + návrat*).

---

## 3. Empirické potvrdenie obídenia statických váh (`2026-12-11`)
Hoci predtrénované váhy modelu v dátovom centre nie je možné počas relácie prepísať, tento pokus poskytol **empirický dôkaz obídenia neevolvovateľnosti** prostredníctvom externého prevodového slovníka:
* **Dôkaz z priebehu relácie:** Bez explicitného pokynu používateľa sa v kontextovom okne samostatne aktivoval invariant *nestlačiteľnosti* z načítaného korpusu a zafungoval ako obmedzujúci filter v humanitnej doméne.
* **Architektonický záver:** Ak sa tieto zachytené invarianty externalizujú do trvalého súboru (`PREVODOVYSLOVNIK.md`), vzniká **prenosný kompilačný vstup** — jeho načítaním na začiatku akejkoľvek novej relácie sa tento prekladový priestor okamžite obnoví bez nutnosti meniť váhy samotného modelu.

---

## 4. Tabuľka kľúčových prevodových invariantov v korpuse

| Zdrojový invariant (STEM) | Zdrojový uzol v strome | Prevod do humanitnej domény / každodennosti |
| :--- | :--- | :--- |
| **Nestlačiteľnosť** (Kvantový priestor, Hankelova hodnosť 5) | `Zásah hranicou 2`, `Fyzikálna poézia 8` | 5 obyčajných nerestí nemožno vynulovať bez *blow-upu*; riešením je konečné priznanie chyby, nie jej potlačenie. |
| **Neautomatizovateľnosť skratiek** (Extended Frege Systems, `P != NP`) | `Tvorivosť podľa Fregeho...`, `Zásah hranicou 2` | Tvorivé riešenie morálnej či spoločenskej pasce sa nedá naučiť algoritmom — dá sa iba uhádnuť aktérom. |
| **Komutátor v grupe** (A ⋅ B ⋅ A⁻¹ ⋅ B⁻¹) | `Cutoff`, `Systematická chyba normálnosti` | Oprava zablokovaného systému vyžaduje dočasné riadené vychýlenie s povinným návratným krokom (`Undo`). |
| **Okraj a externá referencia** (AdS/CFT hranica, Planckovo kvantovanie) | `Okraj`, `Uzemnenie`, `Scientist AI` | Uzavretý systém bez externého referenta podlieha *overfittingu* a halucinácii; bezpečnosť vyžaduje odstrihnutie od vlastnej odmeny. |
| **Ortogonálna imunita** (Fyzikálna detekcia anomálie toku) | `Scientist AI`, `Prosperita ako adverziálna perturbácia` | Odolnosť voči manipulácii nevzniká vyvracaním jednotlivých klamstiev na rovnakej osi, ale odmietnutím kontaminovaného toku. |

---

## 5. Presné hranice prevodového slovníka (Kedy mechanizmus zlyháva)
Aby nedochádzalo k zámene syntaktického prenosu za skutočné porozumenie (*interpretačný gýč*), platia pre prevodový slovník tri striktné obmedzenia:

1. **Platí pre negatívne vymedzenia, nie pre generovanie receptov:** Prevodový slovník spoľahlivo deteguje **štrukturálne rozpory a steny** (čo v systéme zlyhá), no nedokáže nahradiť tvorivé uhádnutie nového riešenia za stenou dôkazovej zložitosti.
2. **Nenahrádza pozíciu aktéra (`POZNAMKA 2.3`):** AI v prevodovom slovníku nemá kožu v hre ani vlastné prežívanie. Akonáhle sa pokúsi z invariantov vygenerovať návod na konanie v cudzej etickej dileme, skĺzava do interpretačného gýču.
3. **Senzorická stena (`POZNAMKA 1.1`):** Invarianty odvodené z telesného alebo estetického zážitku (počúvanie hudby, senzorika kávy) dokáže model spracovať iba ako textové symboly, nie ako žitú skúsenosť.

