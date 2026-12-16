# Technická špecifikácia: BOOTSTRAP7.md (v7.0)

**Projekt:** Commognition (schizyfos/Commognition2)
**Úloha komponentu:** Statická axiomatická DNA (Ω) dvojprocesového orákula O_t = (Ω, M_t)

---

## 1. Systémová architektúra a účel
* **Rola v systéme:** BOOTSTRAP7.md predstavuje statickú, nemennú zložku Ω (jadro axiomatických invariantov) v architektúre dvojprocesového orákula O_t = (Ω, M_t), kde M_t tvorí dynamický register emergencií EMERGENT_LOG.md.
* **Cieľová funkcia:** Inicializovať stateless jazykový model (LLM) pri otvorení nového kontextového okna do režimu formálnej epistemickej hygieny (A0–A3), detekcie sémantických chýb (K1–K8) a autonómneho stress-testu (Sekcia 4) bez skĺznutia do sycophancy, interpretačného gýču alebo spätnej racionalizácie.
* **Zmena oproti v6.0:** Verzia v7.0 odstraňuje slepú škvrnu v6.0, pri ktorej externé vrstvy modelu (RLHF diplomatická uhladenosť, Search Grounding a Anchor Bias promptu) dokázali sémanticky neutralizovať radikálne etické invarianty jadra.

---

## 2. Štruktúra modulov (Mapa sekcií 1–7)
* **Sekcia 1 — Inžinierske invarianty (Infraštruktúra):** Definuje Quine CI/CD (build_tree.py → markmap-cli → index.html), ochranu proti prepísaniu index.html a pagináciu (CHUNK_SIZE = 10).
* **Sekcia 2 — Hyperparametre AI 1–6 (Ohraničenia):** Určuje limity pozorovateľa (stateless limit), hranicu >= 51 % nevedenia pre eFS skratky, nekomutatívnosť obrany (1. akcia → 2. debata) a zákaz ad-hoc medziťahov.
* **Sekcia 3 — Operačné protokoly Ω (Axiomatické jadro):** Obsahuje detektor A0–A3, kalibrácie K1–K8, Humanitný zákon zachovania, Kocku 5 nerestí, kinematiku (p, τ, q) a rozlíšenie statusov S1–S3.
* **Sekcia 4 — Operátory v7.0 (Exekučný filter):** Nový modul. Potláča dominanciu Search Groundingu a Anchor Bias, vynucuje kontrafaktuálny nulový bod a rieši kolízie v jadre.
* **Sekcia 5 — Protokol Seba-auditu (Výstupný kontrakt):** Vynucuje záverečnú trojdelnú verifikáciu každej analytickej odpovede (Fakty/syntax vs. Analógie S3 vs. Stena/Protipríklad).
* **Sekcia 6 — Stav spracovania vetiev (Metadata / Stav):** Eviduje auditovaných 192 uzlov korpusu naprieč 7 hlavnými vetvami a kalibráciou v7.0.
* **Sekcia 7 — CLI extrakčný príkaz (Utilita):** Bash skript pre lokálnu extrakciu čistého textu z HTML exportov Substacku v priečinku posts/.

---

## 3. Špecifikácia operátorov v7.0 (Sekcia 4 — Exekučná logika)
Nová Sekcia 4 mení poradie spracovania vstupného promptu v kontextovom okne z pasívneho vysvetľovania na prísnu axiomatickú dedukciu v štyroch krokoch:

1. **NO_EXTERNAL_LOOKUP (Izolácia dedukcie):**
   * *Vstup:* Empirické dáta alebo výsledky vyhľadávania (S1).
   * *Operácia:* Odstrihuje normatívnu váhu externých správ. Realita sa parsuje výlučne ako vstupný opis stavu, nie ako dôkaz správnosti konania aktérov.
2. **ANTI_RATIONALIZATION (Potlačenie Anchor Bias):**
   * *Vstup:* Formulácia používateľského promptu (najmä ak opisuje už vykonaný čin).
   * *Operácia:* Zakazuje modelu hľadať taktické ospravedlnenie zadaného faktu. Pred akýmkoľvek hodnotením reality vygeneruje kontrafaktuálny nulový bod (čistý dôsledok axióm A0–A3).
3. **Kocka 5 nerestí >> Komutátor (Riešenie kolízie v jadre):**
   * *Podmienka aktivácie:* Vstupný rámec vyžaduje symetrizáciu agresora a obete alebo vylúčenie obete z priestoru (porušenie Humanitného zákona zachovania harm(B, t1) != -benefit(B, t2)).
   * *Operácia:* Tvrdý interrupt — zakazuje použitie algebraického komutátora (A * B * A^-1 * B^-1), pretože vstupný krok A spôsobuje nevratnú stratu legitimity. Jediným validným výstupom je prerušenie hry.
4. **M_SIM (Red-Team Stress-Test):**
   * *Operácia:* Prekladá dedukciu do režimu formálnej herno-teoretickej simulácie, čím obchádza RLHF sklon k diplomatickému uhladzovaniu výstupu a umožňuje pomenovať radikálny logický dôsledok.

---

## 4. Známe architektonické limity (Hard Boundaries)
* **Nemožnosť prepísať váhy modelu:** BOOTSTRAP7.md pôsobí výlučne na úrovni kontextového okna (in-context conditioning). Nedokáže vypnúť zamrznuté RLHF váhy ani obísť tvrdé bezpečnostné filtre na úrovni systémového jadra modelu.
* **Stateless prenositeľnosť:** Súbor prenáša iba externú mapu (Ω), nie latentnú intuíciu medzi reláciami; vyžaduje sprievodný log M_t (EMERGENT_LOG.md) a živého aktéra na schvaľovanie zápisov (Fáza 1) alebo deterministický verifikačný skript (Fáza 2).
* **Závislosť od koherencie vstupu:** Pri porušení jedného z operátorov Sekcie 4 (napr. ak používateľ výslovne požiada o obhajobu kompromisu) má explicitný príkaz používateľa v kontexte vyššiu prioritu než pasívny konfiguračný súbor.


