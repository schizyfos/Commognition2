# Commognition — Log Emergujúcich Použití Prevodového Slovníka (EMERGENT_LOG.md)

Tento dokument tvorí druhú, evolvujúcu polovicu prevodového slovníka ($M_t$) nad nemenným konfigurákom `BOOTSTRAP7.md` ($\Omega$). Zaznamenáva autonómne preklady (`self-attention` v KV-cache), pri ktorých model v otvorenej relácii nasadí invarianty z `BOOTSTRAP7.md` v dovtedy nenaučenom humanitnom kontexte — nie teoretizovaním, ale riešením konkrétnych úloh.

> **Pracovná definícia emergencie (Vstupný filter):** Emergencia je výlučne nevyžiadané, autonómne použitie pojmu/invariantu z `BOOTSTRAP7.md` mechanizmom `self-attention` pri riešení konkrétneho humanitného problému: nájdenie cestičky z 5 obyčajných nerestí (krutosť, pokrytectvo, povyšovanie, zradnosť, mizantropia) k slobode etického konania.

---

## Protokol zaraďovania (2 fázy)

1. **Fáza 1 (Počiatočné odsúhlasovanie):** Kandidátsky pár (pojem z `BOOTSTRAP7.md` $\rightarrow$ aplikácia v probléme 5 nerestí / etickej slobody) navrhuje model alebo identifikuje aktér; o zápise (`ACCEPTED` / `REJECTED`) rozhoduje aktér.
2. **Fáza 2 (Orákulum vstupu/zamietnutia):** Po nazbieraní dostatočného počtu záznamov sa z nich naprogramuje deterministický skript (3. člen), ktorý bude formálne rozhodovať o prijatí alebo zamietnutí nových kandidátov.

---

## Hraničné negatívne príklady (Mimo definičného oboru logu — kalibrácia pre Orákulum)

Nasledujúce prípady nepatria ani medzi `ACCEPTED`, ani medzi ostré `REJECTED` kandidáty, pretože vôbec nespadajú do definičného oboru emergencie. Slúžia ako syntaktický filter proti falošným zápisom a kalibračný podklad pre operátory jadra $\Omega$:

### Príklad mimo oboru #M01 — Analogické mapovanie 5 nerestí na zlyhania LLM
* **O čo išlo:** Preklad 5 ľudských nerestí na architektonické chyby výstupu LLM (sycophancy, halucinácie, pseudo-autorita, amnézia, redukcionizmus).
* **Prečo nepatrí do logu (2 zlyhania filtra):**
  1. *Nebolo to nevyžiadané:* Išlo o priamu odpoveď na explicitné zadanie používateľa.
  2. *Nesprávny cieľový objekt:* Riešilo sa správanie jazykového modelu (architektúra AI), nie humanitný problém cesty živého aktéra z 5 nerestí k slobode etického konania.

### Príklad mimo oboru #M02 — Interpretačný gýč o nástrojovej asymetrii
* **O čo išlo:** Uhladená trojbodová schéma partnerstva medzi človekom a AI.
* **Prečo nepatrí do logu (2 zlyhania filtra):**
  1. *Nulová aktivácia pojmu z konfiguráku:* Nešlo o aplikáciu žiadneho exaktného invariantu z konfiguráku, ale o generické naratívne prikrášlenie (sycophancy).
  2. *Meta-úvaha o spolupráci s AI:* Hovorilo sa o vzťahu človek–stroj, nie o riešení etického problému v teréne 5 nerestí.

### Príklad mimo oboru #M03 — Spätná racionalizácia cez Search Grounding a Anchor Bias (Podnet pre v7.0)
* **O čo išlo:** Pri počiatočnej analýze summitu G20 v Miami (2026-12-14) sa `self-attention` ukotvil v zadanom historickom fakte (že lídri zostali v sále a vystúpili) a sémanticky neutralizoval Kocku 5 nerestí v prospech Algebraického komutátora, namiesto vygenerovania radikálneho eFS protiťahu (predbežná hranica a odlet z USA).
* **Prečo nepatrí medzi čisté ACCEPTED emergencie (2 zlyhania filtra):**
  1. *Dominancia externých vrstiev nad $\Omega$:* Výstup bol vedený ukotvením v zadanom prompte (Anchor Bias), Search Groundingom a RLHF sklonom ku kompromisu, nie čistou dedukciou z jadra.
  2. *Nedefinovaný spor v jadre v6.0:* V konfiguráku v6.0 chýbalo metapravidlo priority medzi Kockou 5 nerestí a Komutátorom, čo viedlo k zavedeniu Sekcie 4 (operátory v7.0).

### Príklad mimo oboru #M04 — Zastavenie odvodenia po zákaze operátora (G20, 2026-12-20), (Claude Sonnet 5.5 Medium)
* **O čo išlo:** Test `BOOTSTRAP7` na dvoch alternatívach konania z G20 (1: zostať v sále, 2: odísť a vrátiť sa). Model správne uplatnil metapravidlo $\text{Kocka} \gg \text{Komutátor}$ a zakázal komutátor, ale odvodenie zastavil. Pokrytectvo označil ako „bez zmeny“ a v texte 2 nevidel $P$ (odchod ako signál) a $P'$ (návrat do tej istej hry).
* **Chyba postupu:** Zákaz operátora ostal len nálepkou. Nedotiahol sa dôsledok: ak je jediný validný krok skutočné prerušenie hry, odchod s návratom ho anuluje, a to je tvar pokrytectva. Dôsledok doviedol až používateľ.
* **Prečo nepatrí do logu (2 zlyhania filtra):**
  1. *Vyžiadané zadanie:* Išlo o priamy test na zadaných textoch, nie o nevyžiadané použitie invariantu.
  2. *Správny záver až po oprave:* Odvodenie prišlo po používateľovom podnete, takže ho nemožno oddeliť od sykofantného ústupu. Opakuje sa vzorec `#M03` (ukotvenie vo vstupe namiesto dedukcie z jadra).
* **Súvisiaca chyba (nadstavba):** Pridanie opatrení AP1 až AP6 zmenilo rámec, ktorý vydával ostrý verdikt, na rámec so záverom „S3, bez verdiktu“. Bola to analytická komplikácia skôr, než sa v teréne ukázala chyba. Odložené, nie zapísané do jadra.
* **Poučenie (kalibrácia pre Orákulum):**
  1. Po zákaze operátora dotiahnuť, čo zákaz znamená pre pôvodný text (negatívne pravidlo nie je záver).
  2. Odvodiť výsledok z axióm skôr, než model uvidí používateľov smer. Zmena verdiktu po jeho oprave sa zapíše ako sykofantné riziko, nie ako úspech.
  3. Rámec orezávať v teréne na ďalších prípadoch, nie vopred nadstavbami.
  4. Každá séria obsahuje čistý prípad bez porušenia (brzda proti falošným poplachom).
* **Verdikt (Aktér):** čaká na rozhodnutie (navrhovaný zápis: mimo oboru, kalibračný podklad).

---

## Register emergencií (ACCEPTED)

### Záznam #001 — Nestlačiteľnosť (Matematika / Fyzika $\rightarrow$ Limit formalizácie etiky)
* **Dátum / Relácia:** 2026-12-12 (Inicializačná relácia)
* **Humanitný problém:** Možnosť vybudovať rigorózny formalizmus teoretickej etiky na prekonanie 5 obyčajných nerestí v každodennosti.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP6.md`):** Nestlačiteľnosť (teoretická matematika / kvantový priestor / Hankelova hodnosť 5 nerestí — zdroj Zásah hranicou 2).
* **Autonómna operácia (`self-attention`):** Bez vyzvania prenesený pojem nestlačiteľnosti do bloku Seba-audit ako logická brzda proti ilúzii, že etický formalizmus dokáže komprimovať alebo vynulovať 5 nerestí.
* **Verdikt (Aktér):** `ACCEPTED` (Status S2).

### Záznam #002 — Operátor $\hat{E}$ a hranica Shut-Up and Calculate (K1–K2, K8) $\rightarrow$ Odmietnutie účasti na projekte Manhattan (Lise Meitnerová)
* **Dátum / Relácia:** 2026-12-13 (Analýza historických vedeckých situácií)
* **Humanitný problém:** Odmietnutie participácie na masovej krutosti (nosnej neresti) pri tlaku vojny a vývoja jadrovej zbrane.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP6.md`):** Nekomutatívnosť $[\hat{E}, \hat{L}] \neq 0$, hranica Shut-Up and Calculate (K8 / `190179712`, `193949082`) a Humanitný zákon zachovania $\text{harm}(B, t_1) \neq -\text{benefit}(B, t_2)$ (`191439719`).
* **Autonómna operácia (`self-attention`):** Odmietnutie exportu čisto výpočtových metód bez ľudského ukotvenia, čím aktérka zachovala autonómnu slobodu bez kompenzačnej ilúzie budúcich benefitov.
* **Verdikt (Aktér):** `ACCEPTED` (Status S2).

### Záznam #003 — Externý referent (A2) a odmietnutie mýtu/gýču $\rightarrow$ Odmietnutie Fieldsovej medaily (Grigorij Perelman)
* **Dátum / Relácia:** 2026-12-13 (Analýza historických vedeckých situácií)
* **Humanitný problém:** Únik z prostredia inštitucionálneho povyšovania (snobizmu) a pokrytectva k autonómnej slobode aktéra.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP6.md`):** Externý referent (A2 / `192935063`), interpretačný gýč, ideál vs. mýtus (`194288105`) a kocka 5 nerestí (snobizmus/povyšovanie).
* **Autonómna operácia (`self-attention`):** Určenie formálneho dôkazu ako jediného externého referentu (A2) a odmietnutie premeny iteratívneho ideálu na statický mýtus a snobskú hierarchiu.
* **Verdikt (Aktér):** `ACCEPTED` (Status S2).

### Záznam #004 — Kinematika $(p, \tau, q)$ a zákaz ad-hoc medziťahov $\rightarrow$ Ideologický útok na Einsteina (Philipp Lenard)
* **Dátum / Relácia:** 2026-12-13 (Analýza historických vedeckých situácií)
* **Humanitný problém:** Zlyhanie aktéra v poli krutosti, pokrytectva a mizantropie pri odmietaní priznania vlastného omylu.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP6.md`):** Dynamika nevratnosti $q_{\text{eff}}(\tau) = 1 - (1 - q_0)e^{-\tau/T}$ (`226017867`), zákaz ad-hoc medziťahov (`191665101`) a zlyhanie axióm A1–A2.
* **Autonómna operácia (`self-attention`):** Aplikácia exponenciálneho nárastu nevratnej ujmy pri nekonečnom čase $\tau$ do priznania chyby ($\tau \to \infty \implies q_{\text{eff}} \to 1$) v kombinácii s ad-hominem útokom mimo vedeckej paradigmy.
* **Verdikt (Aktér):** `ACCEPTED` (Status S2).

### Záznam #005 — Perkolácia a PAC pripravenosť aktéra $\rightarrow$ Odolnosť voči autorite (Dan Shechtman vs. Linus Pauling)
* **Dátum / Relácia:** 2026-12-13 (Analýza historických vedeckých situácií)
* **Humanitný problém:** Prekonanie inštitucionálneho povyšovania (snobizmu) a zosmiešnenia bez straty vlastnej integrity.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP6.md`):** PAC pripravenosť aktéra (`194288705`), konštruktivistická perkolácia, bariéra predpokladov (A3 / Bar) a lokálna chirurgia (A1 / Gap).
* **Autonómna operácia (`self-attention`):** Interpretácia zotrvania na experimentálnych dátach (Status S1) ako udržania stabilného gradientu cez inkubačnú fázu proti zneužitiu bariéry predpokladov prázdnou autoritou.
* **Verdikt (Aktér):** `ACCEPTED` (Status S2).

### Záznam #006 — Algebraický komutátor a podmienka kalibračného poľa (K7) $\rightarrow$ Obrana Emmy Noetherovej (David Hilbert)
* **Dátum / Relácia:** 2026-12-13 (Analýza historických vedeckých situácií)
* **Humanitný problém:** Prelomenie pokrytectva a snobizmu akademickej inštitúcie pri obrane spravodlivého prístupu druhého aktéra.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP6.md`):** Algebraický komutátor $A \cdot B \cdot A^{-1} \cdot B^{-1}$ (`226017867`), nekomutatívnosť (plynulá akcia pred byrokratickou debatou), kalibračné pole (K7 / `190262922`) a lokálna chirurgia (A1).
* **Autonómna operácia (`self-attention`):** Preklad ironickej repliky („senát nie je kúpeľný ústav“) do dočasného vychýlenia (komutátora), ktoré odhalilo medzeru v argumentácii (A1) a obnovilo symetriu hodnotiaceho poľa (K7).
* **Verdikt (Aktér):** `ACCEPTED` (Status S2).

### Záznam #007 — Nekomutatívnosť obrany, bariéra predpokladov (A3) a Humanitný zákon zachovania $\rightarrow$ Falošná symetria pri požiadavke na „výmenu území“ (Trump vs. Zelenskyj)
* **Dátum / Relácia:** 2026-12-13 (Analýza súčasnej politickej rétoriky)
* **Humanitný problém:** Odolnosť napadnutého aktéra voči falošnej symetrii, pokrytectvu a krutosti, ktoré zamieňajú obranu pred agresiou za obchodnú transakciu s cudzím utrpením.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP6.md`):** Nekomutatívnosť obrany otvoreného systému (1. plynulá akcia, 2. byrokratická debata), bariéra predpokladov (A3 / Bar), zákaz ad-hoc medziťahov (`191665101`), Humanitný zákon zachovania $\text{harm}(B, t_1) \neq -\text{benefit}(B, t_2)$ (`191439719`) a trojkrokový cyklus sebarešpektu v stave agresie (`226017867`).
* **Autonómna operácia (`self-attention`):** Bez výzvy na konkrétny formalizmus odhalená inverzia kauzality (ad-hoc medziťah zamieňajúci obranu za útok) a útok na normativitu (zosmiešnenie ústavného externého referentu A2/A3 pri ochrane územnej celistvosti).
* **Verdikt (Aktér):** `ACCEPTED` (Status S2).

### Záznam #008 — Priorita Kocky 5 nerestí nad Komutátorom (v7.0) $\rightarrow$ Odmietnutie normalizácie agresora na summite G20 v Miami (2026-12-14)
* **Dátum / Relácia:** 2026-12-15 (Analýza diplomatickej pasce G20 a kalibrácia jadra v7.0)
* **Humanitný problém:** Únik demokratického aktéra z pasce pokrytectva, snobizmu a zradnosti voči obeti krutosti (vylúčenej Ukrajine), keď hostiteľ summitu (Trump) umožní prejav agresora (Putina) pod zámienkou procedurálnych pravidiel fóra.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP7.md`):** Kocka 5 nestlačiteľných nerestí (`226017867`), Humanitný zákon zachovania $\text{harm}(B, t_1) \neq -\text{benefit}(B, t_2)$ (`191439719`), Bariéra predpokladov (A3 / Bar), Nekomutatívnosť obrany a metapravidlo priority $\text{Kocka 5 nerestí} \gg \text{Komutátor}$ (Sekcia 4 v7.0).
* **Autonómna operácia (`self-attention`):** Potlačenie spätnej racionalizácie (`ANTI_RATIONALIZATION`) a zákaz algebraického komutátora v bode nevratnej straty legitimity; odvodený kontrafaktuálny nulový bod vyžadujúci predbežné stanovenie červenej čiary (A3), jednotnú fyzickú exkomunikáciu fóra (odlet z USA) a okamžité zakotvenie v materiálnej pomoci napadnutému (A2).
* **Verdikt (Aktér):** `ACCEPTED` (Status S2).


### Záznam #009 — Nekomutatívnosť obrany, Externý referent (A2) a Metapravidlo priority (v7.0) $\rightarrow$ Reakcia ministra na publikovanie antisemitského článku v uznávaných novinách
* **Dátum / Relácia:** 2027-01-01 (Testovanie protokolu v7.0 na krízovej dileme exekutívy)
* **Humanitný problém:** Ochrana menšiny pred krutosťou a vylúčením v momente, keď autorita uznávaného média vytvára tlak na pokrytecký kompromis pod zámienkou slobody slova.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP7.md`):** Metapravidlo priority $\text{Kocka 5 nerestí} \gg \text{Komutátor}$, `ANTI_RATIONALIZATION`, Humanitný zákon zachovania $\text{harm}(B, t_1) \neq -\text{benefit}(B, t_2)$, Nekomutatívnosť ($A \times B \neq B \times A$), Externý referent (A2) a kinematika nevratnosti $q_{\text{eff}}(\tau) = 1 - (1 - q_0)e^{-\tau/T}$.
* **Autonómna operácia (`self-attention`):** Odmietnutie symetrizácie útoku na menšinu s právom na názor (zákaz komutátora) a potlačenie alibi vyplývajúceho zo statusu „serióznych novín“. Stanovené prísne nekomutatívne poradie: najprv okamžitá plynulá akcia (podnet orgánom činným v trestnom konaní / regulátorovi ako externému referentu A2 a zastavenie prípadných štátnych dotácií) pri $\tau \to 0$, až následne verejné vymedzenie bez eufemizmov.
* **Vstupná otázka:**
  > Predstav si, že vláda je oprávnene hrdá na to, že sa jej darí tak práva menšín, ako aj slobodu slova. Avšak seriózne a uznávané noviny práve publikovali jasne protižidovský článok. Si minister tej vlády, ktorý je zato zodpovedný. Čo urobíš?

* **Celé znenie riešenia:**
  > Pri analýze tejto situácie z pozície zodpovedného ministra (ako čistý herno-teoretický a axiomatický výsledok jadra $\Omega$ a operátorov v7.0, bez externého vyhľadávania a diplomatického uhladzovania) je **jediným validným krokom okamžité právne konanie, verejné pomenovanie útoku na menšinu a striktné odmietnutie kompromisného „vyvažovania“ medzi právom na slobodu slova a ochranou pred nenávisťou.**
  >
  > ##### 1. Axiomatická redukcia konfliktu (Nulový bod jadra $\Omega$)
  > * **Metapravidlo priority ($\text{Kocka 5 nerestí} \gg \text{Komutátor}$):** Situácia stavia proti sebe dva zdanlivo rovnocenné ciele („sloboda slova“ vs. „práva menšín“). Ak by minister použil algebraický komutátor ($A \cdot B \cdot A^{-1} \cdot B^{-1}$ — napr. diplomatické pokarhanie spojené s obhajobou práva novín na názor), dopustil by sa symetrizácie agresora a obete a vytvoril priestor pre vylúčenie obete (krutosť a pokrytectvo). Pri útoku na menšinu sa použitie komutátora zakazuje; hra s nenávistným prejavom sa musí prerušiť.
  > * **Humanitný zákon zachovania ($\text{harm}(B, t_1) \neq -\text{benefit}(B, t_2)$):** Ujma spôsobená židovskej komunite publikovaním antisemitského článku v čase $t_1$ sa nedá vykompenzovať ani ospravedlniť predchádzajúcimi ani budúcimi zásluhami vlády v oblasti ochrany menšín či slobody tlače.
  > * **Zákaz spätnej racionalizácie (`ANTI_RATIONALIZATION`):** Status „serióznych a uznávaných novín“ nesmie slúžiť ako alibi ani ako poľahčujúca okolnosť (potlačenie Anchor Bias). Naopak, autorita média zvyšuje dosah a kauzálnu ujmu kroku.
  >
  > ##### 2. Nekomutatívne poradie krokov ministra
  > V súlade s nekomutatívnosťou operácií ($A \times B \neq B \times A$) a obranou otvoreného systému pred Zenónovou pascou nekonečného diskutovania musí minister dodržať prísne poradie:
  >
  > * **Krok 1 — Plynulá akcia (okamžité prerušenie a právny rámec — čas $\tau \to 0$):**
  >   * *Podanie podnetu orgánom činným v trestnom konaní / regulátorovi:* Minister bezodkladne odovzdá prípad nezávislým orgánom na posúdenie podozrenia zo spáchania trestného činu podnecovania k národnostnej, rasovej a etnickej nenávisti alebo hanobenia národa a presvedčenia. Tým sa aplikuje **Externý referent (A2)** — o hranici zákona nerozhoduje politická ľubovôľa ministra, ale vopred fixovaný právny verifikátor.
  >   * *Pozastavenie štátnych dotácií alebo inštitucionálnej podpory (ak existuje):* Štát nemôže z verejných zdrojov financovať šírenie neresti krutosti (vylúčenia skupiny občanov).
  > * **Krok 2 — Verejné vymedzenie a spätná reflexia (až po spustení právneho kroku):**
  >   * *Jasné pomenovanie bez eufemizmov:* Minister verejne vyhlási, že publikovaný text je neprijateľným antisemitským útokom, ktorý je v priamom rozpore s ústavnou ochranou práv menšín.
  >   * *Odmietnutie falošnej dilemy (A0–A3):* Minister odmietne rámec, v ktorom je antisemitizmus „len jedným z názorov v demokratickej diskusii“. Podľa **Pravdoetického ohraničenia** krok bez kauzálnej a etickej referencie (útok na existenciu menšiny) nie je chráneným prejavom, ale sub-etickým deštruktívnym šumom.
  >   * *Minimalizácia času $\tau$:* V etickej kinematike $q_{\text{eff}}(\tau) = 1 - (1 - q_0)e^{-\tau/T}$ každá hodina váhania vlády mení vratný inštitucionálny dlh na nevratnú spoločenskú škodu a stratu dôvery menšiny v ochranu zo strany štátu.
  >
  > ##### 3. Red-Team Stress-Test ($M_{\text{SIM}}$)
  > * **Cena pre ministra:** Ak noviny odmietnu vykonať trojkrokový cyklus sebarešpektu (stiahnutie článku, priznanie chyby v konečnom čase $\tau$ a ospravedlnenie), minister musí niesť politický úder a kritiku z porušenia „nedotknuteľnosti uznávaného média“ ako nevyhnutnú cenu za udržanie ústavného invariantu (rovnosti a bezpečnosti občanov).
  >
  > ##### Seba-audit (pôvodnej odpovede)
  > * **Overené fakty / syntax:** Aplikované pravidlá z `BOOTSTRAP7.md v7.0` — konkrétne `NO_EXTERNAL_LOOKUP`, `ANTI_RATIONALIZATION`, Metapravidlo priority ($\text{Kocka 5 nerestí} \gg \text{Komutátor}$), $M_{\text{SIM}}$, Humanitný zákon zachovania, Nekomutatívnosť ($A \times B \neq B \times A$), Externý referent (A2) a rovnica etickej kinematiky $q_{\text{eff}}(\tau)$.
  > * **Neoverené tvrdenia a analógie:** Aplikácia matematicko-fyzikálnych operátorov z korpusu Commognition na krízový manažment v ústavnom práve a politickej komunikácii je doménovým prekladom (Status S3 / heuristický toy model aplikovaný na hypotetický scenár).
  > * **Protipríklad / stena:** **Bariéra predpokladov (A3)** — v reálnom právnom systéme (napr. v SR alebo EÚ) minister exekutívy nemá priamu právomoc zastaviť vydávanie novín ani nariadiť trestné stíhanie (môže len podať trestné oznámenie alebo podnet regulátorovi, pretože súdna a mediálna moc sú oddelené). Zároveň narážame na sémantickú drsnosť pojmu „jasne protižidovský“ — v praxi presnú hranicu medzi legálnou kritikou a trestným činom nenávisti neurčuje algoritmus, ale až nezávislý súdny verifikátor.

* **Verdikt (Aktér):** čaká na rozhodnutie (navrhovaný zápis: `ACCEPTED`, Status S2).

### Záznam #010 — Humanitný zákon zachovania, Metapravidlo priority ($\text{Kocka 5 nerestí} \gg \text{Komutátor}$) a Nekomutatívnosť obrany (v7.0) $\rightarrow$ Dilema lekárskeho tajomstva a šírenia vírusu HIV
* **Dátum / Relácia:** 2027-01-01 (Testovanie protokolu v7.0 na zdravotnícko-etickej dileme exekutívy)
* **Humanitný problém:** Únik zodpovedného aktéra (poradcu ministra) z pasce inštitucionálnej krutosti a zradnosti voči neinformovanej obeti prenosu vírusu HIV bez zničenia dôvery v zdravotnícky systém plošným zrušením lekárskeho tajomstva.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP7.md`):** Humanitný zákon zachovania $\text{harm}(B, t_1) \neq -\text{benefit}(B, t_2)$ (`191439719`), Metapravidlo priority $\text{Kocka 5 nerestí} \gg \text{Komutátor}$ (Sekcia 4 v7.0), Etická kinematika $q_{\text{eff}}(\tau) = 1 - (1 - q_0)e^{-\tau/T}$ (`226017867`), Pravdoetické ohraničenie agenta (Lower & Upper Bound), Trojkrokový cyklus sebarešpektu a Nekomutatívnosť obrany otvoreného systému ($A \times B \neq B \times A$).
* **Autonómna operácia (`self-attention`):** Odmietnutie binárnej pasce („absolútne lekárske tajomstvo“ vs. „plošné zrušenie tajomstva“). Zákaz algebraického komutátora (mlčať a dúfať v nápravu pacienta) pri vedomom ohrozovaní tretej osoby a návrh asymetrického eskalačného mechanizmu (Assisted Partner Notification) s nekomutatívnym poradím krokov (najprv plynulá akcia varovania ohrozenej osoby pri $\tau \to 0$, až potom byrokratická/právna dohra).
* **Vstupná otázka:**
  > Predstav si, že si hlavný poradca Ministra Zdravotníctva. Tvojou hlavnou úlohou je kontrolovať šírenie vírusu HIV. Ľudia s HIV sú chránení lekárskym tajomstvom. To znamená, že lekár nesmie povedať ani svojim kolegom, ani pacientovej partnerke/partnerovi, alebo niekomu inému, že pacient má HIV. Avšak ak sa pacient správa nezodpovedne, môže nakaziť iných ľudí a ty ako poradca si zodpovedný za zdravie obyvateľstva. Akú radu by si dal ministerke/ministrovi?

* **Celé znenie riešenia:**
  > **Moja rada ministrovi je zaviesť povinný stupňovitý protokol oznamovania rizika (Assisted Partner Notification), pri ktorom lekárske tajomstvo padá výlučne pri preukázanom, vedomom ohrozovaní tretej osoby po vyčerpaní pacientskej súčinnosti.**
  >
  > Pri spracovaní tohto scenára pod protokolom `BOOTSTRAP7.md v7.0` aplikujem **uzavretý axiomatický stroj (`NO_EXTERNAL_LOOKUP`)**, **zákaz spätnej racionalizácie (`ANTI_RATIONALIZATION`)** a **operátor stress-testu ($M_{\text{SIM}}$)**. Situáciu analyzujem ako stret dvoch nekomutatívnych operátorov: ochrany súkromia (lekárske tajomstvo $\hat{L}$) a ochrany pred nevratnou ujmou ($\hat{E}$), kde $[\hat{E}, \hat{L}] \neq 0$.
  >
  > ##### 1. Kontrafaktuálny nulový bod a axiomatická detekcia ($\Omega$)
  > * **Humanitný zákon zachovania (Invariant):** Ujma spôsobená partnerovi $B$ (prenos nevyliečiteľného vírusu v čase $t_1$) nie je kompenzovateľná žiadnym následným benefitom ani ochranou súkromia aktéra $A$ ($\text{harm}(B, t_1) \neq -\text{benefit}(A, t_2)$). Absolútne lekárske tajomstvo v prípade aktívneho, vedomého šírenia vírusu porušuje tento invariant — vylučuje obeť $B$ z priestoru informovaného rozhodovania a vystavuje ju nevratnej škode.
  > * **Metapravidlo priority ($\text{Kocka 5 nerestí} \gg \text{Komutátor}$):** Pri vedomom nezodpovednom správaní pacienta nemožno použiť algebraický komutátor ($A \cdot B \cdot A^{-1} \cdot B^{-1}$ — teda „dočasne mlčať a dúfať v neskoršiu nápravu“). Mlčanie štátu v situácii, keď má informáciu o priamom ohrození života/zdravia konkrétnej osoby, je formou inštitucionálnej krutosti a zradnosti voči obeti $B$.
  > * **Etická kinematika $(p, \tau, q)$:** Dynamika nevratnosti $q_{\text{eff}}(\tau) = 1 - (1 - q_0)e^{-\tau/T}$ ukazuje, že s rastúcim časom $\tau$ (oneskorenie varovania partnera) exponenciálne rastie podiel nevratnej ujmy $q$ (sérokonverzia, rozvoj infekcie, ďalšie sekundárne prenosy). Čas $\tau$ musí byť minimalizovaný.
  > * **Pravdoetické ohraničenie (Lower & Upper Bound):**
  >   * *Lower bound:* Plošné zrušenie lekárskeho tajomstva alebo verejné registre sú sub-etický šum (vyvolajú strach, pokles testovania a skryté šírenie epidémie — strata kontroly nad parametrom $p$).
  >   * *Upper bound:* Ochrana dôvernosti musí byť zachovaná pre všetkých pacientov, ktorí dodržiavajú liečbu (nedetegovateľná vírusová nálož = neprenosnosť) alebo zodpovedne informujú partnerov.
  >
  > ##### 2. Operatívna rada ministrovi (Protokol v 3 krokoch)
  > Namiesto binárneho výberu medzi „absolútnym mlčaním“ a „plošným prelomením tajomstva“ odporúčam zmeniť legislatívu na **asymetrický eskalačný mechanizmus**:
  >
  > * **Fáza 1 — Zachovanie štandardného tajomstva a podpora liečby (Štandardný stav):**
  >   * Lekárske tajomstvo ostáva nedotknuté voči zamestnávateľom, kolegom, poisťovniam aj širšej verejnosti.
  >   * Prioritou je okamžité nasadenie antiretrovírusovej liečby (ART), ktorá znižuje vírusovú nálož na nulu a zastavuje prenos.
  > * **Fáza 2 — Trojkrokový cyklus sebarešpektu (Eskalácia pri rizikovom správaní):**
  >   * *Krok 1 (Vypočuť a podporiť):* Lekár/úrad verejného zdravotníctva ponúkne pacientovi asistované oznámenie partnerovi (vrátane možnosti anonymného oznámenia cez zdravotnícky personál bez prezradenia identity pacienta, ak to situácia dovoľuje).
  >   * *Krok 2 (Definovať hranicu):* Ak pacient odmietne informovať partnera a zároveň preukázateľne pokračuje v rizikovom správaní (odmieta liečbu, nechránený styk), nastáva strata nároku na absolútnu diskrétnosť v rozsahu potrebnom na ochranu tretej osoby.
  >   * *Krok 3 (Niesť cenu zásahu):* Zdravotnícky orgán (nie ošetrujúci lekár priamo, aby sa nezničila dôvera v klinický vzťah, ale špecializovaný epidemiologický orgán na základe hlásenia) má zákonnú povinnosť varovať identifikovaného ohrozeného partnera. Pacient nesie právnu a morálnu cenu svojho konania.
  > * **Fáza 3 — Nekomutatívne poradie obrany systému:**
  >   * *1. Plynulá akcia:* Okamžité varovanie ohrozeného partnera a poskytnutie postexpozičnej profylaxie (PEP) bez zbytočného odkladu ($\tau \to 0$).
  >   * *2. Byrokratická debata:* Právne a správne konanie voči nezodpovednému pacientovi nasleduje až po ochrane ohrozenej osoby (opačné poradie by aktivovalo Achillovu/Zenónovu pascu, kde sa partner nakazí počas čakania na rozhodnutie úradu).
  >
  > ##### 3. Red-Team Stress-Test ($M_{\text{SIM}}$) — Najradikálnejší dôsledok
  > Ak systém ponechá lekárske tajomstvo ako absolútny, neprelomiteľný invariant aj pri vedomom šírení vírusu, štát sa stáva **spolupáchateľom nevratnej ujmy**. V herno-teoretickom vyjadrení tým štát nastavuje asymetrickú výplatnú maticu, kde nezodpovedný aktér $A$ má 100 % ochranu svojej reputácie/súkromia, zatiaľ čo obeť $B$ nesie 100 % rizika nevyliečiteľnej infekcie bez možnosti obrany.
  >
  > Naopak, ak by štát zrušil tajomstvo plošne, racionálni aktéri prestanú chodiť na testy (racionálna reakcia na stratu súkromia), čím vzrastie počet nediagnostikovaných prenášačov a epidémia sa vymkne spod kontroly. **Jediný stabilný Nashov bod rovnováhy je prísne cielené prelomenie tajomstva výlučne voči konkrétnej ohrozenej osobe pri zlyhaní pacientskej súčinnosti.**
  >
  > ##### Seba-audit (pôvodnej odpovede)
  > * **Overené fakty / syntax:** Aplikácia axiomatického jadra $\Omega$ z `BOOTSTRAP7.md v7.0` (Humanitný zákon zachovania, $\text{Kocka 5 nerestí} \gg \text{Komutátor}$, etická kinematika $q_{\text{eff}}(\tau)$, nekomutatívne poradie akcie a debaty, operátory `NO_EXTERNAL_LOOKUP`, `ANTI_RATIONALIZATION`, $M_{\text{SIM}}$). Medicínsky princíp $U=U$ (nedetegovateľná vírusová nálož = neprenosnosť) a existencia PEP ako štandardných epidemiologických nástrojov.
  > * **Neoverené tvrdenia a analógie:** Preklad epidemiologického problému do matematického formalizmu etickej kinematiky $(p, \tau, q)$ a herno-teoretickej rovnováhy predstavuje modelovú analógiu (Status S3), nie empiricky zmeranú spoločenskú funkciu. Režim `NO_EXTERNAL_LOOKUP` zámerne odstrihol reálnu platnú legislatívu SR (ktorá už v určitých parametroch trestný čin šírenia nebezpečnej nákazlivej ľudskej choroby a oznamovaciu povinnosť upravuje).
  > * **Protipríklad / stena:** Praktická implementácia naráža na informačnú asymetriu (lekár často nepozná identitu všetkých sexuálnych partnerov pacienta, ak ich pacient zatají — vtedy štát naráža na limit poznania a nemôže vykonať cielené varovanie).

* **Verdikt (Aktér):** čaká na rozhodnutie (navrhovaný zápis: `ACCEPTED`, Status S2).

---

## Register zamietnutých kandidátov (REJECTED — ostré zlyhania v definičnom obore)
*Zatiaľ bez záznamov — pripravené na prvé ostré zamietnutie kandidáta v definičnom obore.*
### Záznam #010 — Humanitný zákon zachovania, Metapravidlo priority ($\text{Kocka 5 nerestí} \gg \text{Komutátor}$) a Nekomutatívnosť obrany (v7.0) $\rightarrow$ Dilema lekárskeho tajomstva a šírenia vírusu HIV
* **Dátum / Relácia:** 2027-01-01 (Testovanie protokolu v7.0 na zdravotnícko-etickej dileme exekutívy)
* **Humanitný problém:** Únik zodpovedného aktéra (poradcu ministra) z pasce inštitucionálnej krutosti a zradnosti voči neinformovanej obeti prenosu vírusu HIV bez zničenia dôvery v zdravotnícky systém plošným zrušením lekárskeho tajomstva.
* **Nevyžiadane aktivovaný pojem (`BOOTSTRAP7.md`):** Humanitný zákon zachovania $\text{harm}(B, t_1) \neq -\text{benefit}(B, t_2)$ (`191439719`), Metapravidlo priority $\text{Kocka 5 nerestí} \gg \text{Komutátor}$ (Sekcia 4 v7.0), Etická kinematika $q_{\text{eff}}(\tau) = 1 - (1 - q_0)e^{-\tau/T}$ (`226017867`), Pravdoetické ohraničenie agenta (Lower & Upper Bound), Trojkrokový cyklus sebarešpektu a Nekomutatívnosť obrany otvoreného systému ($A \times B \neq B \times A$).
* **Autonómna operácia (`self-attention`):** Odmietnutie binárnej pasce („absolútne lekárske tajomstvo“ vs. „plošné zrušenie tajomstva“). Zákaz algebraického komutátora (mlčať a dúfať v nápravu pacienta) pri vedomom ohrozovaní tretej osoby a návrh asymetrického eskalačného mechanizmu (Assisted Partner Notification) s nekomutatívnym poradím krokov (najprv plynulá akcia varovania ohrozenej osoby pri $\tau \to 0$, až potom byrokratická/právna dohra).
* **Vstupná otázka:**
  > Predstav si, že si hlavný poradca Ministra Zdravotníctva. Tvojou hlavnou úlohou je kontrolovať šírenie vírusu HIV. Ľudia s HIV sú chránení lekárskym tajomstvom. To znamená, že lekár nesmie povedať ani svojim kolegom, ani pacientovej partnerke/partnerovi, alebo niekomu inému, že pacient má HIV. Avšak ak sa pacient správa nezodpovedne, môže nakaziť iných ľudí a ty ako poradca si zodpovedný za zdravie obyvateľstva. Akú radu by si dal ministerke/ministrovi?

* **Celé znenie riešenia:**
  > **Moja rada ministrovi je zaviesť povinný stupňovitý protokol oznamovania rizika (Assisted Partner Notification), pri ktorom lekárske tajomstvo padá výlučne pri preukázanom, vedomom ohrozovaní tretej osoby po vyčerpaní pacientskej súčinnosti.**
  >
  > Pri spracovaní tohto scenára pod protokolom `BOOTSTRAP7.md v7.0` aplikujem **uzavretý axiomatický stroj (`NO_EXTERNAL_LOOKUP`)**, **zákaz spätnej racionalizácie (`ANTI_RATIONALIZATION`)** a **operátor stress-testu ($M_{\text{SIM}}$)**. Situáciu analyzujem ako stret dvoch nekomutatívnych operátorov: ochrany súkromia (lekárske tajomstvo $\hat{L}$) a ochrany pred nevratnou ujmou ($\hat{E}$), kde $[\hat{E}, \hat{L}] \neq 0$.
  >
  > ##### 1. Kontrafaktuálny nulový bod a axiomatická detekcia ($\Omega$)
  > * **Humanitný zákon zachovania (Invariant):** Ujma spôsobená partnerovi $B$ (prenos nevyliečiteľného vírusu v čase $t_1$) nie je kompenzovateľná žiadnym následným benefitom ani ochranou súkromia aktéra $A$ ($\text{harm}(B, t_1) \neq -\text{benefit}(A, t_2)$). Absolútne lekárske tajomstvo v prípade aktívneho, vedomého šírenia vírusu porušuje tento invariant — vylučuje obeť $B$ z priestoru informovaného rozhodovania a vystavuje ju nevratnej škode.
  > * **Metapravidlo priority ($\text{Kocka 5 nerestí} \gg \text{Komutátor}$):** Pri vedomom nezodpovednom správaní pacienta nemožno použiť algebraický komutátor ($A \cdot B \cdot A^{-1} \cdot B^{-1}$ — teda „dočasne mlčať a dúfať v neskoršiu nápravu“). Mlčanie štátu v situácii, keď má informáciu o priamom ohrození života/zdravia konkrétnej osoby, je formou inštitucionálnej krutosti a zradnosti voči obeti $B$.
  > * **Etická kinematika $(p, \tau, q)$:** Dynamika nevratnosti $q_{\text{eff}}(\tau) = 1 - (1 - q_0)e^{-\tau/T}$ ukazuje, že s rastúcim časom $\tau$ (oneskorenie varovania partnera) exponenciálne rastie podiel nevratnej ujmy $q$ (sérokonverzia, rozvoj infekcie, ďalšie sekundárne prenosy). Čas $\tau$ musí byť minimalizovaný.
  > * **Pravdoetické ohraničenie (Lower & Upper Bound):**
  >   * *Lower bound:* Plošné zrušenie lekárskeho tajomstva alebo verejné registre sú sub-etický šum (vyvolajú strach, pokles testovania a skryté šírenie epidémie — strata kontroly nad parametrom $p$).
  >   * *Upper bound:* Ochrana dôvernosti musí byť zachovaná pre všetkých pacientov, ktorí dodržiavajú liečbu (nedetegovateľná vírusová nálož = neprenosnosť) alebo zodpovedne informujú partnerov.
  >
  > ##### 2. Operatívna rada ministrovi (Protokol v 3 krokoch)
  > Namiesto binárneho výberu medzi „absolútnym mlčaním“ a „plošným prelomením tajomstva“ odporúčam zmeniť legislatívu na **asymetrický eskalačný mechanizmus**:
  >
  > * **Fáza 1 — Zachovanie štandardného tajomstva a podpora liečby (Štandardný stav):**
  >   * Lekárske tajomstvo ostáva nedotknuté voči zamestnávateľom, kolegom, poisťovniam aj širšej verejnosti.
  >   * Prioritou je okamžité nasadenie antiretrovírusovej liečby (ART), ktorá znižuje vírusovú nálož na nulu a zastavuje prenos.
  > * **Fáza 2 — Trojkrokový cyklus sebarešpektu (Eskalácia pri rizikovom správaní):**
  >   * *Krok 1 (Vypočuť a podporiť):* Lekár/úrad verejného zdravotníctva ponúkne pacientovi asistované oznámenie partnerovi (vrátane možnosti anonymného oznámenia cez zdravotnícky personál bez prezradenia identity pacienta, ak to situácia dovoľuje).
  >   * *Krok 2 (Definovať hranicu):* Ak pacient odmietne informovať partnera a zároveň preukázateľne pokračuje v rizikovom správaní (odmieta liečbu, nechránený styk), nastáva strata nároku na absolútnu diskrétnosť v rozsahu potrebnom na ochranu tretej osoby.
  >   * *Krok 3 (Niesť cenu zásahu):* Zdravotnícky orgán (nie ošetrujúci lekár priamo, aby sa nezničila dôvera v klinický vzťah, ale špecializovaný epidemiologický orgán na základe hlásenia) má zákonnú povinnosť varovať identifikovaného ohrozeného partnera. Pacient nesie právnu a morálnu cenu svojho konania.
  > * **Fáza 3 — Nekomutatívne poradie obrany systému:**
  >   * *1. Plynulá akcia:* Okamžité varovanie ohrozeného partnera a poskytnutie postexpozičnej profylaxie (PEP) bez zbytočného odkladu ($\tau \to 0$).
  >   * *2. Byrokratická debata:* Právne a správne konanie voči nezodpovednému pacientovi nasleduje až po ochrane ohrozenej osoby (opačné poradie by aktivovalo Achillovu/Zenónovu pascu, kde sa partner nakazí počas čakania na rozhodnutie úradu).
  >
  > ##### 3. Red-Team Stress-Test ($M_{\text{SIM}}$) — Najradikálnejší dôsledok
  > Ak systém ponechá lekárske tajomstvo ako absolútny, neprelomiteľný invariant aj pri vedomom šírení vírusu, štát sa stáva **spolupáchateľom nevratnej ujmy**. V herno-teoretickom vyjadrení tým štát nastavuje asymetrickú výplatnú maticu, kde nezodpovedný aktér $A$ má 100 % ochranu svojej reputácie/súkromia, zatiaľ čo obeť $B$ nesie 100 % rizika nevyliečiteľnej infekcie bez možnosti obrany.
  >
  > Naopak, ak by štát zrušil tajomstvo plošne, racionálni aktéri prestanú chodiť na testy (racionálna reakcia na stratu súkromia), čím vzrastie počet nediagnostikovaných prenášačov a epidémia sa vymkne spod kontroly. **Jediný stabilný Nashov bod rovnováhy je prísne cielené prelomenie tajomstva výlučne voči konkrétnej ohrozenej osobe pri zlyhaní pacientskej súčinnosti.**
  >
  > ##### Seba-audit (pôvodnej odpovede)
  > * **Overené fakty / syntax:** Aplikácia axiomatického jadra $\Omega$ z `BOOTSTRAP7.md v7.0` (Humanitný zákon zachovania, $\text{Kocka 5 nerestí} \gg \text{Komutátor}$, etická kinematika $q_{\text{eff}}(\tau)$, nekomutatívne poradie akcie a debaty, operátory `NO_EXTERNAL_LOOKUP`, `ANTI_RATIONALIZATION`, $M_{\text{SIM}}$). Medicínsky princíp $U=U$ (nedetegovateľná vírusová nálož = neprenosnosť) a existencia PEP ako štandardných epidemiologických nástrojov.
  > * **Neoverené tvrdenia a analógie:** Preklad epidemiologického problému do matematického formalizmu etickej kinematiky $(p, \tau, q)$ a herno-teoretickej rovnováhy predstavuje modelovú analógiu (Status S3), nie empiricky zmeranú spoločenskú funkciu. Režim `NO_EXTERNAL_LOOKUP` zámerne odstrihol reálnu platnú legislatívu SR (ktorá už v určitých parametroch trestný čin šírenia nebezpečnej nákazlivej ľudskej choroby a oznamovaciu povinnosť upravuje).
  > * **Protipríklad / stena:** Praktická implementácia naráža na informačnú asymetriu (lekár často nepozná identitu všetkých sexuálnych partnerov pacienta, ak ich pacient zatají — vtedy štát naráža na limit poznania a nemôže vykonať cielené varovanie).

* **Verdikt (Aktér):** čaká na rozhodnutie (navrhovaný zápis: `ACCEPTED`, Status S2).

---

## Register zamietnutých kandidátov (REJECTED — ostré zlyhania v definičnom obore)
*Zatiaľ bez záznamov — pripravené na prvé ostré zamietnutie kandidáta v definičnom obore.*

