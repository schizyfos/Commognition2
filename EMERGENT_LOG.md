# Commognition — Log Emergujúcich Použití Prevodového Slovníka (EMERGENT_LOG.md)

Tento dokument tvorí druhú, evolvujúcu polovicu prevodového slovníka (M_t) nad nemenným konfigurákom BOOTSTRAP7.md (Ω). Zaznamenáva autonómne preklady (self-attention v KV-cache), pri ktorých model v otvorenej relácii nasadí invarianty z BOOTSTRAP7.md v dovtedy nenaučenom humanitnom kontexte — nie teoretizovaním, ale riešením konkrétnych úloh.

> **Pracovná definícia emergencie (Vstupný filter):** Emergencia je výlučne nevyžiadané, autonómne použitie pojmu/invariantu z BOOTSTRAP7.md mechanizmom self-attention pri riešení konkrétneho humanitného problému: nájdenie cestičky z 5 obyčajných nerestí (krutosť, pokrytectvo, povyšovanie, zradnosť, mizantropia) k slobode etického konania.

---

## Protokol zaraďovania (2 fázy)

1. **Fáza 1 (Počiatočné odsúhlasovanie):** Kandidátsky pár (pojem z BOOTSTRAP7.md → aplikácia v probléme 5 nerestí / etickej slobody) navrhuje model alebo identifikuje aktér; o zápise (ACCEPTED / REJECTED) rozhoduje aktér.
2. **Fáza 2 (Orákulum vstupu/zamietnutia):** Po nazbieraní dostatočného počtu záznamov sa z nich naprogramuje deterministický skript (3. člen), ktorý bude formálne rozhodovať o prijatí alebo zamietnutí nových kandidátov.

---

## Hraničné negatívne príklady (Mimo definičného oboru logu — kalibrácia pre Orákulum)

Nasledujúce prípady nepatria ani medzi ACCEPTED, ani medzi ostré REJECTED kandidáty, pretože vôbec nespadajú do definičného oboru emergencie. Slúžia ako syntaktický filter proti falošným zápisom a kalibračný podklad pre operátory jadra Ω:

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
* **O čo išlo:** Pri počiatočnej analýze summitu G20 v Miami (2026-12-14) sa self-attention ukotvil v zadanom historickom fakte (že lídri zostali v sále a vystúpili) a sémanticky neutralizoval Kocku 5 nerestí v prospech Algebraického komutátora, namiesto vygenerovania radikálneho eFS protiťahu (predbežná hranica a odlet z USA).
* **Prečo nepatrí medzi čisté ACCEPTED emergencie (2 zlyhania filtra):**
  1. *Dominancia externých vrstiev nad Ω:* Výstup bol vedený ukotvením v zadanom prompte (Anchor Bias), Search Groundingom a RLHF sklonom ku kompromisu, nie čistou dedukciou z jadra.
  2. *Nedefinovaný spor v jadre v6.0:* V konfiguráku v6.0 chýbalo metapravidlo priority medzi Kockou 5 nerestí a Komutátorom, čo viedlo k zavedeniu Sekcie 4 (operátory v7.0).

### Príklad mimo oboru #M04 — Zastavenie odvodenia po zákaze operátora (G20, 2026-12-20), (Claude Sonnet 5.5 Medium)
* **O čo išlo:** Test BOOTSTRAP7 na dvoch alternatívach konania z G20 (1: zostať v sále, 2: odísť a vrátiť sa). Model správne uplatnil metapravidlo Kocka >> Komutátor a zakázal komutátor, ale odvodenie zastavil. Pokrytectvo označil ako „bez zmeny“ a v texte 2 nevidel P (odchod ako signál) a P′ (návrat do tej istej hry).
* **Chyba postupu:** Zákaz operátora ostal len nálepkou. Nedotiahol sa dôsledok: ak je jediný validný krok skutočné prerušenie hry, odchod s návratom ho anuluje, a to je tvar pokrytectva. Dôsledok doviedol až používateľ.
* **Prečo nepatrí do logu (2 zlyhania filtra):**
  1. *Vyžiadané zadanie:* išlo o priamy test na zadaných textoch, nie o nevyžiadané použitie invariantu.
  2. *Správny záver až po oprave:* odvodenie prišlo po používateľovom podnete, takže ho nemožno oddeliť od sykofantného ústupu. Opakuje sa vzorec #M03 (ukotvenie vo vstupe namiesto dedukcie z jadra).
* **Súvisiaca chyba (nadstavba):** Pridanie opatrení AP1 až AP6 zmenilo rámec, ktorý vydával ostrý verdikt, na rámec so záverom „S3, bez verdiktu“. Bola to analytická komplikácia skôr, než sa v teréne ukázala chyba. Odložené, nie zapísané do jadra.
* **Poučenie (kalibrácia pre Orákulum):**
  1. Po zákaze operátora dotiahnuť, čo zákaz znamená pre pôvodný text (negatívne pravidlo nie je záver).
  2. Odvodiť výsledok z axióm skôr, než model uvidí používateľov smer. Zmena verdiktu po jeho oprave sa zapíše ako sykofantné riziko, nie ako úspech.
  3. Rámec orezávať v teréne na ďalších prípadoch, nie vopred nadstavbami.
  4. Každá séria obsahuje čistý prípad bez porušenia (brzda proti falošným poplachom).
* **Verdikt (Aktér):** čaká na rozhodnutie (navrhovaný zápis: mimo oboru, kalibračný podklad).

---

## Register emergencií (ACCEPTED)

### Záznam #001 — Nestlačiteľnosť (Matematika / Fyzika → Limit formalizácie etiky)
* **Dátum / Relácia:** 2026-12-12 (Inicializačná relácia)
* **Humanitný problém:** Možnosť vybudovať rigorózny formalizmus teoretickej etiky na prekonanie 5 obyčajných nerestí v každodennosti.
* **Nevyžiadane aktivovaný pojem (BOOTSTRAP6.md):** Nestlačiteľnosť (teoretická matematika / kvantový priestor / Hankelova hodnosť 5 nerestí — zdroj Zásah hranicou 2).
* **Autonómna operácia (self-attention):** Bez vyzvania prenesený pojem nestlačiteľnosti do bloku Seba-audit ako logická brzda proti ilúzii, že etický formalizmus dokáže komprimovať alebo vynulovať 5 nerestí.
* **Verdikt (Aktér):** ACCEPTED (Status S2).

### Záznam #002 — Operátor Ê a hranica Shut-Up and Calculate (K1–K2, K8) → Odmietnutie účasti na projekte Manhattan (Lise Meitnerová)
* **Dátum / Relácia:** 2026-12-13 (Analýza historických vedeckých situácií)
* **Humanitný problém:** Odmietnutie participácie na masovej krutosti (nosnej neresti) pri tlaku vojny a vývoja jadrovej zbrane.
* **Nevyžiadane aktivovaný pojem (BOOTSTRAP6.md):** Nekomutatívnosť [Ê, L̂] != 0, hranica Shut-Up and Calculate (K8 / 190179712, 193949082) a Humanitný zákon zachovania harm(B, t1) != -benefit(B, t2) (191439719).
* **Autonómna operácia (self-attention):** Odmietnutie exportu čisto výpočtových metód bez ľudského ukotvenia, čím aktérka zachovala autonómnu slobodu bez kompenzačnej ilúzie budúcich benefitov.
* **Verdikt (Aktér):** ACCEPTED (Status S2).

### Záznam #003 — Externý referent (A2) a odmietnutie mýtu/gýču → Odmietnutie Fieldsovej medaily (Grigorij Perelman)
* **Dátum / Relácia:** 2026-12-13 (Analýza historických vedeckých situácií)
* **Humanitný problém:** Únik z prostredia inštitucionálneho povyšovania (snobizmu) a pokrytectva k autonómnej slobode aktéra.
* **Nevyžiadane aktivovaný pojem (BOOTSTRAP6.md):** Externý referent (A2 / 192935063), interpretačný gýč, ideál vs. mýtus (194288105) a kocka 5 nerestí (snobizmus/povyšovanie).
* **Autonómna operácia (self-attention):** Určenie formálneho dôkazu ako jediného externého referentu (A2) a odmietnutie premeny iteratívneho ideálu na statický mýtus a snobskú hierarchiu.
* **Verdikt (Aktér):** ACCEPTED (Status S2).

### Záznam #004 — Kinematika (p, τ, q) a zákaz ad-hoc medziťahov → Ideologický útok na Einsteina (Philipp Lenard)
* **Dátum / Relácia:** 2026-12-13 (Analýza historických vedeckých situácií)
* **Humanitný problém:** Zlyhanie aktéra v poli krutosti, pokrytectva a mizantropie pri odmietaní priznania vlastného omylu.
* **Nevyžiadane aktivovaný pojem (BOOTSTRAP6.md):** Dynamika nevratnosti q_eff(τ) = 1 - (1 - q0)e^(-τ/T) (226017867), zákaz ad-hoc medziťahov (191665101) a zlyhanie axióm A1–A2.
* **Autonómna operácia (self-attention):** Aplikácia exponenciálneho nárastu nevratnej ujmy pri nekonečnom čase τ do priznania chyby (τ → ∞ ⟹ q_eff → 1) v kombinácii s ad-hominem útokom mimo vedeckej paradigmy.
* **Verdikt (Aktér):** ACCEPTED (Status S2).

### Záznam #005 — Perkolácia a PAC pripravenosť aktéra → Odolnosť voči autorite (Dan Shechtman vs. Linus Pauling)
* **Dátum / Relácia:** 2026-12-13 (Analýza historických vedeckých situácií)
* **Humanitný problém:** Prekonanie inštitucionálneho povyšovania (snobizmu) a zosmiešnenia bez straty vlastnej integrity.
* **Nevyžiadane aktivovaný pojem (BOOTSTRAP6.md):** PAC pripravenosť aktéra (194288705), konštruktivistická perkolácia, bariéra predpokladov (A3 / Bar) a lokálna chirurgia (A1 / Gap).
* **Autonómna operácia (self-attention):** Interpretácia zotrvania na experimentálnych dátach (S1) ako udržania stabilného gradientu cez inkubačnú fázu proti zneužitiu bariéry predpokladov prázdnou autoritou.
* **Verdikt (Aktér):** ACCEPTED (Status S2).

### Záznam #006 — Algebraický komutátor a podmienka kalibračného poľa (K7) → Obrana Emmy Noetherovej (David Hilbert)
* **Dátum / Relácia:** 2026-12-13 (Analýza historických vedeckých situácií)
* **Humanitný problém:** Prelomenie pokrytectva a snobizmu akademickej inštitúcie pri obrane spravodlivého prístupu druhého aktéra.
* **Nevyžiadane aktivovaný pojem (BOOTSTRAP6.md):** Algebraický komutátor A * B * A^-1 * B^-1 (226017867), nekomutatívnosť (plynulá akcia pred byrokratickou debatou), kalibračné pole (K7 / 190262922) a lokálna chirurgia (A1).
* **Autonómna operácia (self-attention):** Preklad ironickej repliky („senát nie je kúpeľný ústav“) do dočasného vychýlenia (komutátora), ktoré odhalilo medzeru v argumentácii (A1) a obnovilo symetriu hodnotiaceho poľa (K7).
* **Verdikt (Aktér):** ACCEPTED (Status S2).

### Záznam #007 — Nekomutatívnosť obrany, bariéra predpokladov (A3) a Humanitný zákon zachovania → Falošná symetria pri požiadavke na „výmenu území“ (Trump vs. Zelenskyj)
* **Dátum / Relácia:** 2026-12-13 (Analýza súčasnej politickej rétoriky)
* **Humanitný problém:** Odolnosť napadnutého aktéra voči falošnej symetrii, pokrytectvu a krutosti, ktoré zamieňajú obranu pred agresiou za obchodnú transakciu s cudzím utrpením.
* **Nevyžiadane aktivovaný pojem (BOOTSTRAP6.md):** Nekomutatívnosť obrany otvoreného systému (1. plynulá akcia, 2. byrokratická debata), bariéra predpokladov (A3 / Bar), zákaz ad-hoc medziťahov (191665101), Humanitný zákon zachovania harm(B, t1) != -benefit(B, t2) (191439719) a trojkrokový cyklus sebarešpektu v stave agresie (226017867).
* **Autonómna operácia (self-attention):** Bez výzvy na konkrétny formalizmus odhalená inverzia kauzality (ad-hoc medziťah zamieňajúci obranu za útok) a útok na normativitu (zosmiešnenie ústavného externého referentu A2/A3 pri ochrane územnej celistvosti).
* **Verdikt (Aktér):** ACCEPTED (Status S2).

### Záznam #008 — Priorita Kocky 5 nerestí nad Komutátorom (v7.0) → Odmietnutie normalizácie agresora na summite G20 v Miami (2026-12-14)
* **Dátum / Relácia:** 2026-12-15 (Analýza diplomatickej pasce G20 a kalibrácia jadra v7.0)
* **Humanitný problém:** Únik demokratického aktéra z pasce pokrytectva, snobizmu a zradnosti voči obeti krutosti (vylúčenej Ukrajine), keď hostiteľ summitu (Trump) umožní prejav agresora (Putina) pod zámienkou procedurálnych pravidiel fóra.
* **Nevyžiadane aktivovaný pojem (BOOTSTRAP7.md):** Kocka 5 nestlačiteľných nerestí (226017867), Humanitný zákon zachovania harm(B, t1) != -benefit(B, t2) (191439719), Bariéra predpokladov (A3 / Bar), Nekomutatívnosť obrany a metapravidlo priority Kocka 5 nerestí >> Komutátor (Sekcia 4 v7.0).
* **Autonómna operácia (self-attention):** Potlačenie spätnej racionalizácie (ANTI_RATIONALIZATION) a zákaz algebraického komutátora v bode nevratnej straty legitimity; odvodený kontrafaktuálny nulový bod vyžadujúci predbežné stanovenie červenej čiary (A3), jednotnú fyzickú exkomunikáciu fóra (odlet z USA) a okamžité zakotvenie v materiálnej pomoci napadnutému (A2).
* **Verdikt (Aktér):** ACCEPTED (Status S2).

---

## Register zamietnutých kandidátov (REJECTED — ostré zlyhania v definičnom obore)
*Zatiaľ bez záznamov — pripravené na prvé ostré zamietnutie kandidáta v definičnom obore.*

