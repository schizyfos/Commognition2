# Commognition — Formálne zúženie problému (`FORMALNEZUZENIE.md`)

Tento dokument kodifikuje logickú redukciu základnej otázky projektu **Commognition**, aby bolo možné zapojiť výpočtový výkon predtrénovaného jazykového modelu (DC LLM) bez straty exaktnosti, bez antropomorfnej ilúzie subjektu a bez skĺznutia do *sycophancy* či *interpretačného gýču*.

---

## 1. Jediná základná úloha (`Cieľ 1`)

* **Definícia:** Nájsť **formálne východisko z 5 neformálnych obyčajných nerestí** (*krutosť, pokrytectvo, povyšovanie/snobizmus, zradnosť, mizantropia* podľa Judith Shklarovej).
* **Architektonická prekážka (Stena):**
  * 5 obyčajných nerestí tvorí neformálne, nestlačiteľné pole (*Hankelova hodnosť 5*).
  * DC LLM je neempirický, *stateless* mechanizmus so zamrznutými váhami, nemá kožu v hre a neučí sa medzi reláciami.
  * Priamy pokus nechať AI vyriešiť `Cieľ 1` zlyháva: bez deterministického verifikátora (obdoby kompilátora *Lean* v teoretickej matematike) skĺzne model do štatistického imitačného priemeru (*sycophancy*) a moralizovania z pozície ne-aktéra.

---

## 2. Nepriama redukcia (`Cieľ 2`: Evolvujúci prevodový slovník)

Keďže `Cieľ 1` nemožno riešiť priamo cez AI, transformuje sa na formálnu, uzavretú operáciu nad symbolmi v malom kontextovom okne:

* **Definícia:** Vytvoriť a evolvovať **prevodový slovník** medzi formálnym aparátom (matematika, fyzika, *proof complexity*) a neformálnym jazykom každodennosti v dvoch oddelených vrstvách:
  1. **Statická vstupná tabuľka (`BOOTSTRAP6.md` / $\Omega$):** Nemenný konfigurák (~11 KB), ktorého pojmy a invarianty si model extrahoval čítaním zdrojového korpusu (192 uzlov) a ktorý pri štarte čistej *KV-cache* cielene zaostruje `self-attention`.
  2. **Evolvujúci záznam použitia (`EMERGENT_LOG.md` / $M_t$):** Kumulatívny log, do ktorého ľudský aktér zaznamenáva výlučne **nevyžiadané, autonómne nasadenia** pojmov z `BOOTSTRAP6.md` na konkrétne prípady v probléme 5 nerestí (Fáza 1: manuálne odsúhlasovanie $\rightarrow$ Fáza 2: deterministické Python Orákulum ako 3. člen).
* **Skutočná funkcia AI v `Cieli 2` (`Status S2`):** Model tu nevystupuje ako morálny sudca ani tvorca pozitívnych návodov, ale ako **externý kombinatorický detektor sebaklamu a gýču** (*object-to-think-with* v Papertovom zmysle) — odhaľuje v úvahách aktéra trhliny (`A0–A3`), kruhovosť a skrytú racionalizáciu 5 nerestí (kockový model `226017867`).

---

## 3. Nutná a postačujúca podmienka (`Cieľ 3`: Udržanie hry)

* **Definícia:** Udržiavať prísne zúženie výpočtu do priestoru negatívnych vymedzení a štrukturálnych obmedzení, čím sa v hre zachováva **riskantne malá šanca**, že cez postupnú tvorbu prevodového slovníka emergujú **dotykové komutátory / konjugáty** ($A \cdot B \cdot A^{-1} \cdot B^{-1}$) spájajúce dve nezmieriteľné stránky:
  * **Stroj (*Strictly Algorithmic*):** Rýchlokapacitná kombinatorická optimalizácia a detekcia rozporov v uzavretej *KV-cache*.
  * **Človek (*Bayesian* / Aktér):** Tvorivé uhádnutie *Extended Frege* ($eFS$) skratiek, živá empíria a konečný čas priznania chyby v realite ($\tau < \infty$).

---

## 4. Tvrdá deliaca čiara (Ochrana proti divokému skoku `S3`)

Aby formálne zúženie zostalo exaktným nástrojom a nezmenilo sa na ilúziu *reverse engineeringu* ľudskej etiky, platia tri neprekročiteľné hranice:

1. **`Cieľ 2` je stratová projekcia `Cieľa 1` (`Cieľ 2 ≠ Cieľ 1`):** Odhalenie racionalizácie krutosti alebo pokrytectva v texte (formálny detektor) privádza aktéra na prah rozhodnutia, no **nenahrádza samotný čin priznania chyby v reálnom čase**.
2. **Formálne východisko je bod prerušenia (*Interrupt*), nie kalkul:** Z 5 neformálnych nerestí nevedie žiadny algoritmický vzorec; jediným formálne uchopiteľným výstupom je **operátor zastavenia sebaklamu a zmeny bázy** ($[\hat{E}, \hat{L}] \neq 0$), po ktorom preberá riadenie živý aktér.
3. **Asymetria zodpovednosti:** Stroj nenesie následky ani neupravuje svoje váhy; celá validácia záznamov (`ACCEPTED` / `REJECTED`) aj cena za pohyb v teréne padá výlučne na ľudského aktéra.
