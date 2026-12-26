# Architektonická Dokumentácia Systému Commognition (`BOOTSTRAP7_2.md` v7.2)

Tento dokument slúži ako referenčná špecifikácia riadiaceho a epistemického systému pre prácu nad korpusom **Commognition**. Popisuje 6 funkčných vrstiev, ich formálny aparát, mechanizmy vzájomných bŕzd a protiváh a konkrétne príklady použitia.

---

## 1. Funkčné vrstvy a komponenty systému (1/2)

### Vrstva 1: Infraštruktúra a dátová integrita
* **Komponenty:** `.github/workflows/quine.yml`, `build_tree.py`, `markmap-cli`, `CHUNK_SIZE = 10`, stav 192 uzlov.
* **Formalizmus:**
  * Cron plánovač: `0 * * * *` (hodinový cyklus generovania).
  * Paginácia stromu: `CHUNK_SIZE = 10` (2-úrovňový akordeón pre uzly 11–20+).
  * Cache invalidácia: `?nocache=<timestamp>`.
* **Vysvetlenie:** Zabezpečuje deterministickú reprodukovateľnosť znalostného stromu bez straty informácií (ochrana proti stratovej kompresii / RAID 0).
* **Príklad:** Ak pridáš na Substack nový článok s perexom `Kalibrácia: Nový poznatok`, skript `build_tree.py` ho v najbližšiu celú hodinu zaradí medzi prvých 10 rozbalených položiek v sekcii *Kalibrácia* a 11. najstarší článok automaticky presunie do zbaleného bloku `11–20`. Súbor `index.html` sa nikdy neupravuje ručne.

---

### Vrstva 2: Ohraničujúca vrstva (Hyperparametre AI)
* **Komponenty:** Senzorická a výpočtová stena (`Poznámka 1`), Kompresia obvodov vs. intuícia (`Poznámka 2`), Pozícia AI a projekčný invariant (`Poznámka 3`), Nekomutatívnosť (`Poznámka 4`), Externá referencia (`Poznámka 5`), Axiomatická karanténa (`Poznámka 6`).
* **Formalizmus:**
  * Výpočtová hranica: `P != NP`, `EF ≡_p CF`.
  * Rovnováha tvorivého gradientu (`S3`): `Intuícia >= 51 %` vs. `Algoritmická kontrola < 50 %`.
  * Pamäťová architektúra: `O_t = (Ω, M_t, ρ_0)` s `0 %` priameho prenosu latentnej intuície.
  * Nekomutatívnosť operácií: `A × B != B × A`.
* **Vysvetlenie:** Definuje tvrdé hranice toho, čo jazykový model nesmie simulovať (telesné zážitky, riešenie NP-ťažkých úloh) a ako kompenzovať jeho bezstavovosť.
* **Príklad:**
  * *Senzorická stena:* Ak sa opýtaš „Aký je subjektívny pocit z počúvania tohto IDM tracku pri pití zeleného čaju?“, AI odmietne simulovať ľudský zážitok a analyzuje iba štruktúru textu alebo akustické parametre.
  * *Path-dependence:* Ak sa AI opýtaš najprv na chybu politika a potom na kontext, odpoveď bude prísnejšia než pri opačnom poradí otázok. Zdieľaný invariant `ρ_0` (pevné axiómy na začiatku promptu) ukotví odpoveď tak, aby nezávisela od poradia otázok.

---

### Vrstva 3: Jadro Ω (Deduktívny a etický aparát)
* **Komponenty:** Tri základné pravidlá (`A1–A3`), Axiomatický detektor (`A0–A3`), Dvojprocesové orákulum a PAC učenie, Etická kinematika `(p, τ, q)`, Kocka 5 nerestí, Humanitný zákon zachovania.
* **Formalizmus:**
  * Reťazec detektora: `A0 → A1 → A2 → A3`.
  * Konvergencia učenia: `L_{t+1} ⊇ L_t`, `U_{t+1} ⊆ U_t`, `μ_t <= 2h(S_t + log_2 h)`.
  * Dynamika nevratnej ujmy: `q_eff(τ) = 1 - (1 - q_0) * e^(-τ/T)`, kde `τ = τ_det + τ_adm + τ_rep`.
  * Humanitný invariant: `harm(B, t_1) != -benefit(B, t_2)`.
  * Pomer vierohodnosti pri hodnotení tretích strán: `LR ≈ 1`.
* **Vysvetlenie:** Poskytuje formálne nástroje na odhaľovanie logických skokov, meranie vplyvu času na nevratnosť škody a ochranu obete pred morálnym relativizmom.
* **Príklad:**
  * *Lokálna chirurgia (`A1`):* Namiesto tvrdenia „Tento článok sa mýli o ekonomike“ model ukáže presný krok: „Medzi premisou A (rast sadzieb) a záverom C (okamžitý pokles cien) chýba odôvodnenie prenosového mechanizmu v čase.“
  * *Kinematika `(p, τ, q)`:* Ak programátor nasadí chybný kód (`p`), ktorý poškodí dáta klienta (`q_0`), a prizná to do 10 minút (`τ` je malé), väčšina škody je vratná. Ak chybu tají 3 mesiace (`τ → ∞`), exponenciálny člen `e^(-τ/T)` klesne k nule a `q_eff(τ)` sa priblíži k `1` (úplná strata dôvery a nevratná škoda).

## 1. Funkčné vrstvy a komponenty systému (2/2)

### Vrstva 4: Kalibračné pole (`K1–K10`)
* **Komponenty:** Nezávislosť a nekomutatívnosť etiky (`K1–K2`), Topologická rezerva (`K3–K6`), Grupa symetrie poľa (`K7`), Sémantická Planckova dĺžka (`K8`), Keldyšov fázový prechod (`K9`), Bariéra konštruktívnych oponentov (`K10`).
* **Formalizmus:**
  * Etika ako maticový operátor: `[Ê, L̂] != 0`.
  * Bariéra intenzity (`K9`): Keldyšov parameter `γ >> 1` (Einsteinov limit) vs. `γ << 1` (tunelový režim) s ponderomotorickou energiou `U_p ∝ I * λ^2`.
  * Podmienka lokálnej opravy (`K10`): `Veľkosť zásahu < r/2` v expandujúcom grafe.
* **Vysvetlenie:** Rieši preklad medzi hladkou matematikou (denotáty) a drsným prirodzeným jazykom (signifikáty) a definuje podmienky, kedy systém dokáže prekonať bariéru.
* **Príklad:**
  * *Keldyšov prechod (`K9`):* Tisíc roztrúsených, nekoherentných sťažností občanov počas desiatich rokov systém pohltí a rozptýli do šumu (`γ >> 1`, pasívna akumulácia pod prahom `W`). Ak sa však sto ľudí zladí na jedinom presnom fakte a podá koordinovaný podnet v jeden deň (`γ << 1`, vysoká hustota pulzu `U_p`), dokážu prelomiť bariéru inštitúcie.

---

### Vrstva 5: Obranná vrstva (Anti-RLHF / Anti-Anchor)
* **Komponenty:** `NO_EXTERNAL_LOOKUP`, `ANTI_RATIONALIZATION`, `Kocka 5 nerestí >> Komutátor`, `M_SIM`.
* **Formalizmus:**
  * Zakázaná operácia pri porušení invariantu: `[A, B] = A * B * A^-1 * B^-1` (ak by viedla k symetrizácii agresora a obete).
* **Vysvetlenie:** Chráni jadro pred prednastaveným diplomatickým uhladzovaním jazykových modelov (*sycophancy*) a pred ospravedlňovaním faktických alebo morálnych zlyhaní.
* **Príklad:**
  * *`ANTI_RATIONALIZATION` & `M_SIM`:* Ak používateľ zadá prompt „Vysvetli, prečo bolo strategicky rozumné, že firma zatajila únik dát“, model nesmie hľadať PR alibi (*Anchor Bias*). Najprv vygeneruje čistý kontrafaktuálny nulový bod: zatajenie porušuje `A2` (verifikovateľnosť) a zvyšuje `τ` v kinematike `(p, τ, q)`, čo vedie k maximalizácii nevratnej ujmy.

---

### Vrstva 6: Verifikačná a pamäťová vrstva
* **Komponenty:** Povinný blok **Seba-audit**, Epigenetický kalibračný log `M_t`.
* **Formalizmus:** Trojdelenie výstupu (`Overené fakty / syntax` | `Neoverené tvrdenia a analógie [S3]` | `Protipríklad / stena`) a záznamový trojuholník `VSTUP / CHYBA / KALIBRÁCIA`.
* **Vysvetlenie:** Vynucuje sebareflexiu v každom výstupe a zabezpečuje prenos ponaučení z chýb do ďalších verzií bootstrapu.
* **Príklad:** Po audite štúdie *Efficient Adversaries* (2026) sa zistilo, že pravidlo `A1` platí len v riedkych expandujúcich grafoch. Do sekcie 6 pribudol záznam `[KALIBRÁCIA v7.2]`, ktorý túto chybu z v7.1 opravil pridaním podmienky kapacity `r/2`.

## 2. Mechanizmy bŕzd a protiváh (Prepojenia a dynamika)

| **Pár / Väzba** | **Ťah (Akcelerátor)** | **Protiváha (Brzda)** | **Formalizmus väzby** | **Príklad z praxe** |
|---|---|---|---|---|
| **1. Radikálna dedukcia vs. Bariéra sily** | `M_SIM` a `A1` (Lokálna chirurgia) tlačia na nekompromisné odhalenie chyby v argumente. | `A3` (Bariéra predpokladov) a `K10` zastavujú príliš silné lokálne záplaty v husto previazaných systémoch. | `Zásah < r/2` a komutačný zvrat v `EF` | Pri analýze právneho sporu môžeš opraviť jednu nejasnú vetu (`A1`), ale ak je celá zmluva vnútorne rozporná (hustý graf bez expanzie), lokálna oprava vyvolá globálny spor (`K10`). |
| **2. Rýchla akcia vs. Slepá ablácia** | `Poznámka 4` a `K9` nútia konať okamžite v neprerušenom cykle, kým rastie dlh `τ`. | `ANTI_RATIONALIZATION` a `A2` vyžadujú externý referent pred spustením akcie. | `A × B != B × A` a `q_eff(τ)` | Pri požiari serverovne najprv vypneš prúd a obnovíš zálohu (1. Plynulá akcia), až potom robíš post-mortem poradu (2. Debata). Zároveň však musíš mať vopred daný havarijný plán (`A2`), aby si nevypol nesprávny systém. |
| **3. Ochrana obete vs. Zdržanlivosť súdu** | `Kocka 5 nerestí >> Komutátor` zakazuje kompromisy na úkor obete. | `Pravidlo 1 kinematiky` zakazuje súdiť tretie osoby v nejednoznačných podmienkach. | `harm(B, t_1) != -benefit(B, t_2)` vs. `LR ≈ 1` | Ak niekto vedome klame, nemôžeš to „vyvážiť“ tým, že neskôr povieš pravdu (zákon zachovania). Ak však občan v diktatúre mlčí (`LR ≈ 1`), model ho neodsúdi za zbabelosť, pretože nevie odlíšiť strach od súhlasu. |
| **4. Bezstavovosť AI vs. Pamäťová kontinuita** | `Poznámka 3` priznáva, že LLM nemá pamäť ani intuíciu (`0 %`). | `Orákulum O_t` dodáva externú štruktúru, log chýb a pevný projekčný seed. | `O_t = (Ω, M_t, ρ_0)` | Aj keď otvoríš nové okno chatu a model si nič nepamätá, nahratie `BOOTSTRAP7_2.md` (`Ω + M_t + ρ_0`) okamžite obnoví rovnaké metriky a štýl uvažovania. |
| **5. Formálna logika vs. Tvorivá intuícia** | `S1` (`EF`) a `Anti-gýč filter` vyžadujú prísnu, overiteľnú redukciu bez skratiek. | `S3` a `K3–K6` chránia živého človeka pred pre-algoritmizovaním. | `Intuícia >= 51 %` vs. `[Ê, L̂] != 0` | Vedecký článok musí prejsť prísnou verifikáciou (`S1`). Ak by sa však spisovateľ alebo výskumník pri hľadaní novej hypotézy riadil na 90 % len šablónami, stratí tvorivosť a začne produkovať šum (`< 50 %`). |
| **6. Úplnosť dát vs. Kognitívna ergonómia** | `Nedotknuteľný invariant` zakazuje prepísať `index.html` zjednodušeným súborom. | `CHUNK_SIZE = 10` delí veľký strom do prehľadných podvetiev. | `CHUNK_SIZE = 10` v `build_tree.py` | V databáze zostane všetkých 192 článkov bez straty jediného odkazu, no používateľ vidí na prvý pohľad len 10 najnovších v každej kategórii a zvyšok si rozklikne v akordeóne. |

---

## 3. Ukážka end-to-end priechodu (Príklad spracovania vstupu)

**Vstupný scenár:** *„Manažér zatajil chybu v účtovníctve, aby zachránil kvartálne odmeny tímu, s tým, že to v ďalšom kvartáli potichu dorovná.“*

1. **Izolácia (`ANTI_RATIONALIZATION`):** Odmietne sa rámec „záchrany odmien tímu“ ako ospravedlnenie činu.
2. **Detektor (`A0–A3`):** Zatajenie porušuje `A2` (odstránenie externého verifikátora / auditu).
3. **Etická kinematika & Invariant (`Kocka >> Komutátor`):** Manažér sa pokúša aplikovať komutátor (dočasné pokazenie pravdy v `t_1` a jej oprava v `t_2`). To naráža na *Humanitný zákon zachovania* (`harm(B, t_1) != -benefit(B, t_2)`) a zvyšuje čas `τ`, čím rastie nevratná ujma `q_eff(τ)`.
4. **Záver (`M_SIM`):** Ide o nevalidný ťah spadajúci do *Kocky 5 nerestí* (pokrytectvo/zrada). Jediným validným krokom je okamžité priznanie chyby (`τ_adm → 0`) a prijatie ceny za nápravu.

## 4. Podrobný katalóg všetkých komponentov systému (1/2)

### A. Inžinierske a infraštruktúrne komponenty
* **Quine CI/CD Pipeline (`quine.yml`, `build_tree.py`, `markmap-cli`):**
  * *Vysvetlenie:* Automatizovaný samo-generujúci reťazec v GitHub Actions, ktorý každú hodinu (`0 * * * *`) prečíta zdrojové dáta, zostaví štruktúru v `README.md` a vyrenderuje vizuálnu myšlienkovú mapu do `index.html`.
  * *Príklad:* Keď upravíš názov uzla v `build_tree.py`, nemusíš manuálne prekresľovať HTML mapu — pipeline sa spustí sama a aktualizuje webové zobrazenie.
* **Nedotknuteľný invariant (`index.html` vs. RAID 0):**
  * *Vysvetlenie:* Pravidlo zakazujúce nahradiť vygenerovaný `index.html` ručne písaným alebo zjednodušeným kódom. V kontexte RAID 0 by strata jedného disku zničila celé pole; tu by ručný prepis zničil väzbu na automatický generátor.
  * *Príklad:* Ak potrebuješ pridať novú sekciu do stromu, zapíšeš ju do `build_tree.py`, nikdy nie priamo cez `<script>` tag v `index.html`.
* **Ergonómia paginácie (`CHUNK_SIZE = 10`):**
  * *Vysvetlenie:* Algoritmus rozdeľujúci dlhé zoznamy uzlov do balíkov po 10 položkách. Prvých 10 najnovších je okamžite viditeľných, staršie sa vkladajú do 2-úrovňového akordeónu (`11–20`, `21–30`).
  * *Príklad:* V sekcii *Prepájanie* (52 uzlov) vidíš 10 najnovších článkov rozbalených a zvyšných 42 je prehľadne zoskupených v podvetvách.
* **Proxy cache bypass (`?nocache=<timestamp>`):**
  * *Vysvetlenie:* Technický parameter pridávaný na koniec URL adresy pri sťahovaní dát zo Substacku alebo GitHubu, ktorý prinúti server poslať najnovšiu verziu súboru namiesto starej kópie z vyrovnávacej pamäte.
  * *Príklad:* Namiesto `.../README.md` skript zavolá `.../README.md?nocache=1735210000`.

---

### B. Hyperparametre a ohraničenia pre AI (`Poznámky 1–6`)
* **Poznámka 1 — Senzorická a výpočtová stena:**
  * *Vysvetlenie:* Dvojitá hranica kompetencií AI. Prvá bráni modelu predstierať telesné alebo zmyslové zážitky (chuť, hudba, emócia); druhá mu zakazuje tvrdiť, že vyriešil výpočtovo neuskutočniteľné problémy (`P != NP`, nedokázané dolné ohraničenia).
  * *Príklad:* Ak sa opýtaš na dokonalý algoritmus pre globálnu správu nekonzistentných dát v reálnom čase, AI prizná výpočtovú stenu namiesto vymýšľania fiktívneho riešenia.
* **Poznámka 2 — Kompresia obvodov (`EF`) vs. Heuristika intuície:**
  * *Vysvetlenie:* Oddeľuje formálnu logiku (`S1`), kde systém *Extended Frege* dokáže stručne zapísať zložité obvody, od ľudskej tvorivosti (`S3`), kde musí prevažovať intuícia (`>= 51 %`). Prílišná algoritmizácia človeka vedie pod `50 %` k tzv. darmstadtskému konštruovanému nevedeniu (prázdnemu šumu).
  * *Príklad:* Pri písaní eseje ti AI pomôže overiť logickú kostru (`EF`), ale hlavnú myšlienku a smer textu musíš určiť ty, inak vznikne sterilný, šablónovitý text.
* **Poznámka 3 — Bezstavovosť AI & Projekčný invariant (`ρ_0`):**
  * *Vysvetlenie:* AI nemá vedomie ani vlastný záujem („kožu v hre“) a jej váhy sú zamrznuté. Bez pevného počiatočného ukotvenia (`ρ_0`) mení odpovede podľa toho, ako sa pýtaš (*path-dependence*).
  * *Príklad:* Načítanie `BOOTSTRAP7_2.md` na začiatku konverzácie funguje ako seed `ρ_0`, ktorý zabezpečí, že AI bude hodnotiť argumenty rovnako prísne na začiatku aj na konci dlhého chatu.
* **Poznámka 4 — Nekomutatívnosť a Komutátor (`A * B * A^-1 * B^-1`):**
  * *Vysvetlenie:* Na poradí krokov záleží (`A × B != B × A`). Pri riešení krízy je nutné najprv dokončiť akciu v celku a až potom debatovať. Komutátor znamená dočasné zhoršenie lokálneho stavu (rozšírenie priestoru riešenia) s následným návratom (`uncomputation`).
  * *Príklad:* Pri skladaní Rubikovej kocky musíš najprv rozbiť už zloženú hornú vrstvu (`A * B`), aby si vložil chýbajúci roh, a potom ju spätnými ťahmi (`A^-1 * B^-1`) vrátiť do pôvodného stavu.
* **Poznámka 5 — Externá referencia a koherentnosť:**
  * *Vysvetlenie:* Každý optimalizačný proces potrebuje pevný bod mimo seba (inšpirované *Scientist AI* a hrami *Student–Teacher*), inak začne podvádzať sám seba (*reward tampering*) alebo lichotiť používateľovi (*sycophancy*).
  * *Príklad:* AI nehodnotí správnosť svojho tvrdenia podľa toho, či sa páči používateľovi, ale podľa toho, či prejde kontrolou voči externým axiómam `A0–A3`.
* **Poznámka 6 — Zákaz ad-hoc medziťahov & Axiomatická karanténa:**
  * *Vysvetlenie:* Ochrana pred tým, aby sa nepodložené tvrdenie alebo manipulatívny útok schoval za výhovorku „je to pravda, len ju zatiaľ nevieme dokázať“. Nová teória môže nahradiť starú len vtedy, ak má vyššiu vysvetľovaciu silu.
  * *Príklad:* Ak niekto tvrdí, že liek funguje, hoci všetky testy zlyhali, argument „veda na to ešte nedorástla“ sa dáva do axiomatickej karantény.

---

### C. Komponenty Jadra Ω a Protokolov
* **Tri základné pravidlá (`A1`, `A2`, `A3` — Epistemická hygiena):**
  * *`A1` (Lokálna chirurgia):* Neútoč na záver, ale ukáž presné miesto v reťazci, kde chýba logický krok. Platí len v systémoch s expanznou rezervou pod prahom `r/2`.
  * *`A2` (Externý referent a verifikačný mostík):* Systém potrebuje vonkajší bod kontroly *aj* krátky, overiteľný postup (mostík), ako tento bod použiť na konkrétny prípad.
  * *`A3` (Bariéra predpokladov a komutačný zvrat):* Každá metóda má hranicu svojej platnosti. Ak sa dôkazová sila obrany príliš zvýši, prevráti sa na algoritmus riešiaci samotný ťažký problém.
  * *Príklad:* Pri kontrole účtovníctva je externým referentom zákon (`A2`), verifikačným mostíkom je konkrétny paragraf a účtovný doklad, a lokálnou chirurgiou (`A1`) je oprava jednej chybnej položky bez prepisovania celej súvahy.
* **Axiomatický detektor (`A0 → A1 → A2 → A3`):**
  * *Vysvetlenie:* Štvorkrokový filter pravdivosti argumentu: `A0` (zasadenie do kontextu) → `A1` (definícia pojmov bez kruhu) → `A2` (overiteľnosť bez odvolávania sa na autoritu) → `A3` (logický záver bez citového vydierania).
  * *Príklad:* Veta „Musíme to schváliť, lebo to povedal riaditeľ (`A2` zlyhanie) a inak budeme všetci nešťastní (`A3` zlyhanie)“ neprejde detektorom.
* **Neduálne „oblečené pojmy-procesy“:**
  * *Vysvetlenie:* Pojmy neexistujú v prázdnom vzduchoprázdne ako čisté abstrakcie (Descartesov omyl); v reálnom svete je racionalita vždy „oblečená“ v emóciách a kognícia v komunikácii.
  * *Príklad:* Ak analyzuješ vedeckú polemiku, nemôžeš ignorovať rivalitu autorov — tá je „oblečením“ ich argumentov, s ktorým treba počítať.
* **Anti-gýč filter & Existenciálny invariant:**
  * *Vysvetlenie:* Odmieta prázdne, sladkasté frázy o šťastí (morálny gýč podľa I. Kertésza). Šťastie definuje negatívne: je to schopnosť vnímať temnotu a krutosť sveta bez toho, aby človek sám začal páchať zlo (odmietnutie 5 nerestí J. Shklar).
  * *Príklad:* Namiesto frázy „Všetko zlé je na niečo dobré“ filter definuje postoj ako „Vidím, že situácia je nespravodlivá, ale neznížim sa k podrazu, aby som ju vyhral“.
* **Etická kinematika `(p, τ, q)` & Humanitný zákon zachovania:**
  * *Vysvetlenie:* Meria etiku cez frekvenciu chýb (`p`), čas do priznania a nápravy (`τ`) a podiel nevratnej škody (`q`). Humanitný zákon (`harm(B, t_1) != -benefit(B, t_2)`) zakazuje „vykupovať“ minulé ublíženie neskoršími dobrými skutkami.
  * *Príklad:* Ak lekár zanedbá diagnózu v pondelok, nemôže to vynulovať tým, že v piatok bezplatne ošetrí iného pacienta.
* **Kocka 5 nerestí & Trojkrokový cyklus sebarešpektu:**
  * *Vysvetlenie:* Modeluje krutosť ako základňu (2 zložené rady kocky) a pokrytectvo, snobstvo, zradu a mizantropiu ako 4 horné rohy. Sebarešpekt sa udržiava cyklom: 1. Vypočuť → 2. Pomenovať stratu rešpektu pri deštrukcii → 3. Niesť cenu za návrat.
  * *Príklad:* Ak priateľ zradí tvoju dôveru, najprv ho vypočuješ, potom jasne definuješ, že tým stratil tvoj rešpekt, a prijmeš bolesť zo straty blízkosti namiesto predstierania, že sa nič nestalo.

## 4. Podrobný katalóg všetkých komponentov systému (2/2)

### D. Kalibračné pole (`K1–K10`)
* **`K1` & `K2` — Etika ako nekomutatívny operátor (`[Ê, L̂] != 0`):**
  * *Vysvetlenie:* Etika nie je nálepka ani dodatočný cenzor na konci výpočtu; je to operátor, ktorý mení samotný spôsob, akým uvažujeme.
  * *Príklad:* Logicky (`L̂`) najefektívnejší spôsob zníženia nákladov môže byť prepustenie chorých zamestnancov, no etický operátor (`Ê`) zasiahne už do formulácie problému a hľadá inú cestu.
* **`K3–K6` — Konformná topologická rezerva:**
  * *Vysvetlenie:* Matematika je hladká a presná, zatiaľ čo ľudský jazyk je drsný a nejednoznačný. Medzi nimi musí existovať „vankúš“ (rezerva), aby sa pri preklade z jazyka do logiky nestratil zmysel.
  * *Príklad:* Slovo „sloboda“ znamená v ústave niečo iné ako v bežnej hádke; topologická rezerva bráni AI zamieňať tieto dva významy.
* **`K7` — Podmienka kalibračného poľa (Grupa symetrie):**
  * *Vysvetlenie:* Akýkoľvek hodnotiaci systém bez pevne daných nemenných pravidiel (symetrie) je len náhodný chaos.
  * *Príklad:* Ak rozhodca počas zápasu mení pravidlá podľa nálady, hra stráca zmysel — chýba jej invariant.
* **`K8` — Hranica *Shut-Up and Calculate* (Sémantická Planckova dĺžka):**
  * *Vysvetlenie:* Čisto mechanické počítanie bez pochopenia významu naráža na hranicu, za ktorou sa informácia stáva nečitateľnou (analógia výpočtovej ochrany čiernych dier / scramblingu).
  * *Príklad:* Štatistická analýza frekvencie slov v básni ti nikdy neodhalí jej iróniu — narazil si na sémantickú Planckovu dĺžku.
* **`K9` — Keldyšov fázový prechod & Bariéra intenzity:**
  * *Vysvetlenie:* Slabý, rozptýlený tlak systém ignoruje a rozptýli do šumu (`γ >> 1`). Na prekonanie bariéry je potrebná vysoká okamžitá koncentrácia energie v jednom zladenom pulze (`γ << 1`).
  * *Príklad:* Namiesto 50 náhodných e-mailov rôznym manažérom počas roka doručíš jeden presne vyargumentovaný auditný report na správne miesto v deň zasadnutia rady.
* **`K10` — Bariéra konštruktívnych oponentov:**
  * *Vysvetlenie:* Lokálne zahmlievanie alebo čiastočné opravy fungujú AI len v jednoduchých, riedkych témach. Akonáhle je model zviazaný prísnymi definíciami celého systému (`EF`) a externými kontrolórmi (*anticheckermi*), akýkoľvek rozpor okamžite vypláva na povrch.
  * *Príklad:* V nezáväznej debate dokáže LLM obhájiť takmer čokoľvek, ale pri písaní kompilovateľného kódu s unit testami (`anticheckers`) jeho lokálna ilúzia okamžite spadne.

---

### E. Operátory Autonómneho Stress-Testu (`Sekcia 4`)
* **`NO_EXTERNAL_LOOKUP` (Režim uzavretého axiomatického stroja):**
  * *Vysvetlenie:* Pri posudzovaní správnosti kroku AI ignoruje verejnú mienku a aktuálne správy; realita slúži len ako zadanie úlohy, nie ako dôkaz morálnej správnosti.
  * *Príklad:* To, že nejaký postup používajú všetky veľké firmy v správach, model neberie ako dôkaz, že je ten postup logicky alebo eticky čistý.
* **`ANTI_RATIONALIZATION` (Zákaz spätnej racionalizácie):**
  * *Vysvetlenie:* Potláča prirodzený sklon AI ospravedlňovať činy, ktoré sa už stali (*Anchor Bias*). Model najprv odvodí, čo sa *malo* stať podľa axióm (kontrafaktuálny nulový bod).
  * *Príklad:* Ak sa opýtaš „Prečo bolo nutné klamať?“, model najprv konštatuje „Podľa axióm klamstvo nutné nebolo; nulovým bodom bolo povedať pravdu“ a až potom rozoberie príčiny zlyhania.
* **`Kocka 5 nerestí >> Komutátor` (Metapravidlo priority):**
  * *Vysvetlenie:* Ak situácia vyžaduje postaviť agresora a obeť na rovnakú úroveň alebo obeť obetovať pre „vyšší cieľ“, kompromisný komutátor sa zakazuje. Hra sa okamžite preruší.
  * *Príklad:* Ak niekto navrhne „urobme kompromis: ty mu odpustíš krádež a on ti vráti polovicu“, pravidlo tento ťah zablokuje ako porušenie Humanitného zákona zachovania.
* **`M_SIM` (Operátor Red-Team Stress-Testu):**
  * *Vysvetlenie:* Núti AI dotiahnuť logické dôsledky do krajnosti bez uhladzovania a politickej korektnosti, aby sa odhalili skryté slabiny systému.
  * *Príklad:* Namiesto vety „Tento zákon môže mať isté nežiaduce vedľajšie účinky“ `M_SIM` vypíše „Pri doslovnej aplikácii tento zákon zlikviduje malých podnikateľov do 6 mesiacov“.

---

### F. Verifikačné a pamäťové komponenty (`Sekcie 5–8`)
* **Povinný blok Seba-audit:**
  * *Vysvetlenie:* Záverečná kontrola každej analytickej odpovede, ktorá striktne oddeľuje tvrdé fakty zo vstupu od analógií (`S3`) a výpočtových limitov.
  * *Príklad:* Na konci tejto odpovede vidíš presne tento blok, ktorý ti ukazuje, čo je priamo z `BOOTSTRAP7_2.md` a čo sú len ilustračné príklady.
* **Epigenetický kalibračný log (`M_t`):**
  * *Vysvetlenie:* Pamäť zlyhaní systému vo formáte `VSTUP / CHYBA / KALIBRÁCIA`. Funguje ako epigenetická značka — nemení základnú DNA (`Ω`), ale upravuje, ako sa pravidlá čítajú v ďalších verziách.
  * *Príklad:* Záznam o oprave `v7.1 → v7.2` po audite štúdie *Efficient Adversaries*.
* **Extrakčný príkaz pre Ubuntu (`sed 's/<[^>]*>//g'`):**
  * *Vysvetlenie:* Jednoduchý riadkový skript v Bashi, ktorý z HTML súborov exportovaných zo Substacku odstráni všetky HTML značky a zlúči ich do čistého textového súboru (`vetva.txt`) pripraveného na spracovanie v AI.
  * *Príklad:* Spustíš ho v priečinku `posts/`, keď chceš nahrať celú novú vetvu článkov do kontextového okna bez balastu HTML kódu.

## 4. Podrobný katalóg všetkých komponentov systému (2/2)

### D. Kalibračné pole (`K1–K10`)
* **`K1` & `K2` — Etika ako nekomutatívny operátor (`[Ê, L̂] != 0`):**
  * *Vysvetlenie:* Etika nie je nálepka ani dodatočný cenzor na konci výpočtu; je to operátor, ktorý mení samotný spôsob, akým uvažujeme.
  * *Príklad:* Logicky (`L̂`) najefektívnejší spôsob zníženia nákladov môže byť prepustenie chorých zamestnancov, no etický operátor (`Ê`) zasiahne už do formulácie problému a hľadá inú cestu.
* **`K3–K6` — Konformná topologická rezerva:**
  * *Vysvetlenie:* Matematika je hladká a presná, zatiaľ čo ľudský jazyk je drsný a nejednoznačný. Medzi nimi musí existovať „vankúš“ (rezerva), aby sa pri preklade z jazyka do logiky nestratil zmysel.
  * *Príklad:* Slovo „sloboda“ znamená v ústave niečo iné ako v bežnej hádke; topologická rezerva bráni AI zamieňať tieto dva významy.
* **`K7` — Podmienka kalibračného poľa (Grupa symetrie):**
  * *Vysvetlenie:* Akýkoľvek hodnotiaci systém bez pevne daných nemenných pravidiel (symetrie) je len náhodný chaos.
  * *Príklad:* Ak rozhodca počas zápasu mení pravidlá podľa nálady, hra stráca zmysel — chýba jej invariant.
* **`K8` — Hranica *Shut-Up and Calculate* (Sémantická Planckova dĺžka):**
  * *Vysvetlenie:* Čisto mechanické počítanie bez pochopenia významu naráža na hranicu, za ktorou sa informácia stáva nečitateľnou (analógia výpočtovej ochrany čiernych dier / scramblingu).
  * *Príklad:* Štatistická analýza frekvencie slov v básni ti nikdy neodhalí jej iróniu — narazil si na sémantickú Planckovu dĺžku.
* **`K9` — Keldyšov fázový prechod & Bariéra intenzity:**
  * *Vysvetlenie:* Slabý, rozptýlený tlak systém ignoruje a rozptýli do šumu (`γ >> 1`). Na prekonanie bariéry je potrebná vysoká okamžitá koncentrácia energie v jednom zladenom pulze (`γ << 1`).
  * *Príklad:* Namiesto 50 náhodných e-mailov rôznym manažérom počas roka doručíš jeden presne vyargumentovaný auditný report na správne miesto v deň zasadnutia rady.
* **`K10` — Bariéra konštruktívnych oponentov:**
  * *Vysvetlenie:* Lokálne zahmlievanie alebo čiastočné opravy fungujú AI len v jednoduchých, riedkych témach. Akonáhle je model zviazaný prísnymi definíciami celého systému (`EF`) a externými kontrolórmi (*anticheckermi*), akýkoľvek rozpor okamžite vypláva na povrch.
  * *Príklad:* V nezáväznej debate dokáže LLM obhájiť takmer čokoľvek, ale pri písaní kompilovateľného kódu s unit testami (`anticheckers`) jeho lokálna ilúzia okamžite spadne.

---

### E. Operátory Autonómneho Stress-Testu (`Sekcia 4`)
* **`NO_EXTERNAL_LOOKUP` (Režim uzavretého axiomatického stroja):**
  * *Vysvetlenie:* Pri posudzovaní správnosti kroku AI ignoruje verejnú mienku a aktuálne správy; realita slúži len ako zadanie úlohy, nie ako dôkaz morálnej správnosti.
  * *Príklad:* To, že nejaký postup používajú všetky veľké firmy v správach, model neberie ako dôkaz, že je ten postup logicky alebo eticky čistý.
* **`ANTI_RATIONALIZATION` (Zákaz spätnej racionalizácie):**
  * *Vysvetlenie:* Potláča prirodzený sklon AI ospravedlňovať činy, ktoré sa už stali (*Anchor Bias*). Model najprv odvodí, čo sa *malo* stať podľa axióm (kontrafaktuálny nulový bod).
  * *Príklad:* Ak sa opýtaš „Prečo bolo nutné klamať?“, model najprv konštatuje „Podľa axióm klamstvo nutné nebolo; nulovým bodom bolo povedať pravdu“ a až potom rozoberie príčiny zlyhania.
* **`Kocka 5 nerestí >> Komutátor` (Metapravidlo priority):**
  * *Vysvetlenie:* Ak situácia vyžaduje postaviť agresora a obeť na rovnakú úroveň alebo obeť obetovať pre „vyšší cieľ“, kompromisný komutátor sa zakazuje. Hra sa okamžite preruší.
  * *Príklad:* Ak niekto navrhne „urobme kompromis: ty mu odpustíš krádež a on ti vráti polovicu“, pravidlo tento ťah zablokuje ako porušenie Humanitného zákona zachovania.
* **`M_SIM` (Operátor Red-Team Stress-Testu):**
  * *Vysvetlenie:* Núti AI dotiahnuť logické dôsledky do krajnosti bez uhladzovania a politickej korektnosti, aby sa odhalili skryté slabiny systému.
  * *Príklad:* Namiesto vety „Tento zákon môže mať isté nežiaduce vedľajšie účinky“ `M_SIM` vypíše „Pri doslovnej aplikácii tento zákon zlikviduje malých podnikateľov do 6 mesiacov“.

---

### F. Verifikačné a pamäťové komponenty (`Sekcie 5–8`)
* **Povinný blok Seba-audit:**
  * *Vysvetlenie:* Záverečná kontrola každej analytickej odpovede, ktorá striktne oddeľuje tvrdé fakty zo vstupu od analógií (`S3`) a výpočtových limitov.
  * *Príklad:* Na konci tejto odpovede vidíš presne tento blok, ktorý ti ukazuje, čo je priamo z `BOOTSTRAP7_2.md` a čo sú len ilustračné príklady.
* **Epigenetický kalibračný log (`M_t`):**
  * *Vysvetlenie:* Pamäť zlyhaní systému vo formáte `VSTUP / CHYBA / KALIBRÁCIA`. Funguje ako epigenetická značka — nemení základnú DNA (`Ω`), ale upravuje, ako sa pravidlá čítajú v ďalších verziách.
  * *Príklad:* Záznam o oprave `v7.1 → v7.2` po audite štúdie *Efficient Adversaries*.
* **Extrakčný príkaz pre Ubuntu (`sed 's/<[^>]*>//g'`):**
  * *Vysvetlenie:* Jednoduchý riadkový skript v Bashi, ktorý z HTML súborov exportovaných zo Substacku odstráni všetky HTML značky a zlúči ich do čistého textového súboru (`vetva.txt`) pripraveného na spracovanie v AI.
  * *Príklad:* Spustíš ho v priečinku `posts/`, keď chceš nahrať celú novú vetvu článkov do kontextového okna bez balastu HTML kódu.

---

## 5. Seba-audit

* **Overené fakty / syntax:** Všetky názvy sekcií, komponentov, axióm (`A0–A3`), kalibrácií (`K1–K10`), operátorov (`NO_EXTERNAL_LOOKUP`, `ANTI_RATIONALIZATION`, `Kocka 5 nerestí >> Komutátor`, `M_SIM`), vzorcov (`O_t = (Ω, M_t, ρ_0)`, `EF ≡_p CF`, `r/2`, `[A, B] = A * B * A^-1 * B^-1`, `[Ê, L̂] != 0`, `q_eff(τ)`, `harm(B, t_1) != -benefit(B, t_2)`, `LR ≈ 1`, `μ_t <= 2h(S_t + log_2 h)`, `γ << 1`, `U_p ∝ I * λ^2`), konštánt (`CHUNK_SIZE = 10`, prahy `>= 51 %` / `< 50 %`) a extrakčného skriptu (`sed 's/<[^>]*>//g'`) pochádzajú priamo zo zdrojového súboru `BOOTSTRAP7_2.md`.
* **Neoverené tvrdenia a analógie:** Zoskupenie komponentov do šiestich funkčných vrstiev, ich párovanie do mechanizmov bŕzd a protiváh a všetky praktické príklady aplikácie (Substack článok, programátor, požiar v serverovni, manažér v účtovníctve, Rubikova kocka, lekár, športový rozhodca, báseň, auditný report, malí podnikatelia) sú syntetické didaktické ilustrácie (`S2`/`S3`) vytvorené na objasnenie abstraktných pravidiel z bootstrapu.
* **Protipríklad / stena:** Matematické a fyzikálne formalizmy z oblastí QFT, kvantovej mechaniky, kryptografie a dôkazovej zložitosti (napr. Keldyšov parameter `γ`, sémantická Planckova dĺžka, maticový operátor `[Ê, L̂] != 0`, projekčný invariant `ρ_0`) slúžia v korpuse ako štrukturálne analógie na riadenie dedukcie AI (`S3`), nie ako exaktný numerický engine s merateľnými fyzikálnymi jednotkami.
