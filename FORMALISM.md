# FORMALISM.md — Formálna špecifikácia architektúry Commognition (v7.0)

Tento dokument definuje matematický, logický a operačný aparát systému **Commognition** na základe referenčného protokolu `BOOTSTRAP7.md v7.0`. Cieľom formalizmu je oddeliť prísnu dedukciu od štatistického šumu jazykových modelov (LLM) a zabrániť sémantickému rozriedeniu jadra.

---

## 1. Architektúra Orákula a Stavový priestor

Systém je definovaný ako dvojprocesové orákulum `O_t` v diskrétnom čase `t`:

    O_t = (Ω, M_t)

* **Ω (Fixné axiomatické jadro / DNA):** Nemenná množina procedurálnych axióm (A0–A3), algebraických operátorov a etických invariantov. Predstavuje tvrdé ohraničenie výpočtu.
* **M_t (Epigenetické metylácie / Externá mapa):** Kumulatívny log kalibrácií chýb (`VSTUP / CHYBA / KALIBRÁCIA`, `EMERGENT_LOG.md`, kalibrácie K1–K8).
* **Stateless limit a Kvantový Zenónov efekt:** Jazykový model funguje ako bezstavová funkcia `f_θ(x)` so zamrznutými váhami `θ` (elasticita bez plasticity). Prenos `M_t` medzi kontextovými oknami má 0 % prenosu latentnej intuície aktéra; slúži výlučne ako externá topologická mapa nad `Ω`.

---

## 2. Epistemická hygiena a Axiomatický detektor (A0–A3)

Každý vstupný argument prechádza sekvenčným filtrom štyroch axióm:

1. **A0 (Kontextová forma):** Identifikácia argumentovej štruktúry v jej lokálnom rámci.
2. **A1 (Lokálna chirurgia / Gap):** Definovateľnosť bez kruhovosti. Namiesto vyvracania obsahu systém lokalizuje presný chýbajúci krok (`Δ`), kde odvodenie skočilo bez zdôvodnenia. Štruktúra dôkazu je totožná s výpočtom jeho výsledku.
3. **A2 (Externý referent):** Overiteľnosť bez odvolávania sa na prázdnu autoritu. Platí podmienka neuzavretosti: systém bez referentu mimo seba sa nemôže korektne kalibrovať (ochrana pred sebareferenčným zacyklením a *reward tampering*).
4. **A3 (Bariéra predpokladov / Uzavretosť):** Odvodzovanie musí byť uzavreté bez emocionálneho premostenia. Každá metóda má hranicu platnosti určenú vlastnými predpokladmi (v zmysle bariér Picha a Santhanama), vrátane tohto formalizmu.

### Epistemická stratifikácia (EZ)
Každý výstupný výrok je povinne klasifikovaný do jednej z troch tried:
* **S1:** Empirický, experimentálny alebo formálne dokázaný základ.
* **S2:** *Educated guess* (odôvodnený odhad podopretý čiastočnou štruktúrou).
* **S3:** Špekulácia, medzidoménová analógia alebo heuristický *toy model*.

---

## 3. Dôkazová zložitosť a Hranice učenia

* **Uhádnuteľnosť skratiek v Extended Frege Systems (eFS):** Nová definičná skratka (`r ≡ β`) sa nedá vygenerovať plochou gradientovou optimalizáciou; vyžaduje tvorivé uhádnutie živým aktérom s vnútorným modelom celku.
* **Prah 51 % nevedenia:** Pre udržanie hustoty abstraktnej štruktúry musí v procese prevažovať nevedenie/intuícia (`≥ 51 %`). Pri poklese pod `50 %` nastáva algoritmický šum (*darmstadtské konštruované nevedenie*) alebo *kríza zriedenia*.
* **Monotónna konvergencia a PAC pripravenosť:** Učenie prebieha ako konštruktivistická perkolácia s ohraničeným priestorom hypotéz:

      L_{t+1} ⊇ L_t,   U_{t+1} ⊆ U_t,   μ_t ≤ 2h(S_t + log_2 h)

* **Výpočtová a senzorická stena:** Systém odmieta vydávať výpočtovo neuskutočniteľné problémy za stenou dôkazovej zložitosti (`P ≠ NP`, nedokázané *lower bounds*, NP-hard *scrambling* hologramu) za hotové algoritmy a neposudzuje telesné/senzorické kvality.

---

## 4. Nekomutatívna algebra etiky a logiky

Etika nie je post-hoc filter ani sémantická nálepka, ale maticový operátor `Ê`, ktorý nekomutuje s operátorom formálnej logiky `L̂`:

    [Ê, L̂] = Ê·L̂ - L̂·Ê ≠ 0

### Algebraický komutátor a poradie operácií
Pri riešení porušených stavov záleží na poradí krokov (`A × B ≠ B × A`). Oprava prebieha ako komutátor:

    C = A * B * A^-1 * B^-1

kde dochádza k dočasnému vychýleniu (pokazeniu čiastkovej štruktúry) a následnému návratnému kroku (*Undo / uncomputation*). Pri obrane otvoreného systému platí prísna postupnosť: **1. Plynulá akcia** (dokončenie cyklu) -> **2. Reflexia**.

---

## 5. Pravdoetické kalibračné pole a Etická kinematika

* **Ohraničenie agenta:**
  * *Lower bound:* Krok bez kauzálnej referencie je sub-etický šum.
  * *Upper bound:* Unitarita — zachovanie predchádzajúcich overených referencií.
* **Humanitný zákon zachovania (Invariant):** Ujma spôsobená subjektu `B` v čase `t1` nie je algebraicky vyrušiteľná neskorším benefitom v čase `t2` ani transferom na iný subjekt:

      harm(B, t1) ≠ -benefit(B, t2)

* **Toy model etickej kinematiky `(p, τ, q)`:**
  * `p`: frekvencia omylu.
  * `τ = τ_det + τ_adm + τ_rep`: celkový čas od detekcie chyby po jej priznanie a nápravu.
  * `q_eff(τ)`: efektívny podiel nevratnej ujmy rastúci exponenciálne s časom nepriznania chyby:

        q_eff(τ) = 1 - (1 - q0) * e^(-τ/T)

* **Kocka 5 nerestí (J. Shklar):** Dve zložené vrstvy predstavujú nosnú neresť (*krutosť*); štyri zle orientované rohy tretej vrstvy reprezentujú *pokrytectvo, snobstvo, zradu* a *mizantropiu*. Jediným validným ťahom aktéra v tomto poli je konečný čas `τ < ∞` priznania vlastnej chyby.

---

## 6. Operátory autonómneho Stress-Testu (v7.0)

Štyri ochranné operátory brániace diplomatickému uhladzovaniu a spätnej racionalizácii:

1. **`NO_EXTERNAL_LOOKUP`:** Odstrihnutie normatívneho vplyvu externých správ (S1) na samotnú dedukciu. Empíria slúži len ako vstupný scenár, nie ako dôkaz správnosti.
2. **`ANTI_RATIONALIZATION`:** Potlačenie *Anchor Bias* promptu. Model nesmie hľadať alibi pre vykonaný čin; najprv generuje kontrafaktuálny nulový bod priamo z `Ω`.
3. **Metapravidlo priority (`Kocka 5 nerestí >> Komutátor`):** Ak scenár vyžaduje symetrizáciu agresora a obete alebo porušuje Humanitný zákon zachovania, použitie komutátora `A * B * A^-1 * B^-1` je zakázané. Validným výstupom je okamžité prerušenie hry.
4. **`M_SIM` (Red-Team Stress-Test):** Vyvodenie najradikálnejšieho logického a herno-teoretického dôsledku axióm bez kompromisov.

---

## 7. Kalibračné invarianty (K1–K8) a Inžinierske pravidlá

* **Topologická rezerva (K3–K6):** Preklad medzi hladkým STEM aparátom (denotáty) a fraktálnou drsnosťou prirodzeného jazyka (signifikáty) vyžaduje konformnú rezervu.
* **Podmienka symetrie (K7) a Sémantická Planckova dĺžka (K8):** Kalibračné pole bez fixnej grupy symetrie degraduje na arbitrárnu fluktuáciu; čisto výpočtový prístup bez externého ukotvenia zlyháva na hranici sémantickej Planckovej dĺžky.
* **Inžiniersky invariant repozitára:** `build_tree.py -> README.md -> markmap-cli -> index.html`. Súbor `index.html` sa nikdy neupravuje manuálne (ochrana proti stratovej kompresii).

