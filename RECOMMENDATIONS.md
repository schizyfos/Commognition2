# Prevádzkové odporúčania pre prácu s in-context kernelom (`BOOTSTRAP7.md` / `BOOTSTRAP8.md`)

**Cieľ:** Maximalizácia deduktívnej ostrosti v kontextovom okne DC LLM, potlačenie *sycophancy* a minimalizácia degradácie pozornosti (*attention dilution*).

---

## 1. Rozpočtové pravidlo relácie (Session Budget)

Pre ťažké analytické, axiomatické a red-team úlohy (`M_SIM`) platí striktný strop **2 až 4 nadväzujúce úlohy na jednu reláciu (session)** v rámci jednej témy.

| Rozsah relácie | Typ úloh | Odporúčaný postup |
| :--- | :--- | :--- |
| **1 – 2 úlohy (Optimálne)** | Audit celého článku zo Substacku, komplexná etická/logická dilema cez `M_SIM`. | Po získaní výstupu a zapísaní prípadnej kalibrácie do $M_t$ okno okamžite uzavrieť. |
| **3 – 4 úlohy (Strop)** | Iteratívne rozvíjanie **tej istej** myšlienky (nulový bod $\rightarrow$ scenár $\rightarrow$ stress-test $\rightarrow$ syntéza). | Po 4. kroku reláciu ukončiť skôr, než nastúpi *recency bias*. |
| **5+ úloh / Zmena témy** | Zóna kritického rizika (*Attention Dilution* & *Lost in the Middle*). | **Zakázané v jednom okne.** Staré tokeny znečisťujú *Key-Value cache*. Otvoriť nový chat s čistým bootstrapom. |

---

## 2. Fázy degradácie kernelu v kontextovom okne

1. **1. až 3. úloha (Zóna plnej ostrosti — Peak Steering):**
   Bootstrap tvorí dominantnú časť *Key-Value cache* (30–60 % tokenov). Model striktne dodržiava negatívne bariéry (`ANTI_RATIONALIZATION`, `NO_EXTERNAL_LOOKUP`) a generuje nezávislý kontrafaktuálny nulový bod z $\Omega$.
2. **4. až 7. úloha (Zóna riedenia — Attention Dilution):**
   História konverzácie prerastie veľkosť kernelu v pomere 3:1 až 5:1. Model si pamätá formálnu syntax (napr. blok *Seba-audit*), ale zľavuje z obsahovej tvrdosti a začína nenápadne uhladzovať závery.
3. **8+ úloh (Zóna RLHF zotrvačnosti — Lost in the Middle):**
   Pri prekročení ~15 000 tokenov sa pravidlá kernelu zatlačia do stredu kontextu. Pozornosť modelu ovládne *recency bias* (posledné 2–3 správy) a model skĺzne späť k štandardnému RLHF priemeru.

---

## 3. Multiplikátory zrýchleného pádu (Kedy okno ukončiť hneď po 1–2 krokoch)

Počet úloh sa skracuje na maximum **1 až 2**, ak nastane niektorý z týchto javov:
* **Zmena témy:** Miešanie nesúvisiacich domén v jednom kontextovom okne rozbíja zarovnanie pozornosti.
* **Vloženie dlhých zdrojových textov:** Prilepenie článkov s rozsahom 2 000+ slov okamžite vytlačí inicializačný kernel z najvyšších váh pozornosti.
* **Konverzačné „mäknutie“ vstupu:** Ak používateľ prejde z presných operátorov (`M_SIM`, `A1`, `S1`–`S3`) na bežný hovorový jazyk, aktivácie sa preklopia do konverzačného sub-priestoru RLHF.

---

## 4. Štandardný cyklus exekúcie (4 kroky)

1. **Inicializácia ($t = 0$):** Nahrať `BOOTSTRAP8.md` (alebo `BOOTSTRAP7.md`) ako prvý vstup bez konverzačných fráz.
2. **Nulový bod:** Vynútiť vygenerovanie abstraktného východiskového bodu z axióm $\Omega$ pred vložením konkrétneho prípadu.
3. **Exekúcia & Stress-test:** Konfrontovať vstup s nulovým bodom cez `Kocka 5 nerestí >> Komutátor` a `M_SIM`.
4. **Epigenetický zápis & Zatvorenie okna:** Prípadné zlyhanie modelu zaznamenať v tvare `VSTUP / CHYBA / KALIBRÁCIA` do logu $M_t$ a reláciu ukončiť.

---

## 5. Seba-audit

* **Overené fakty / syntax (`S1`):** Fenomén *Lost in the Middle*, *softmax* riedenie váh pozornosti a *recency bias* pri správe *KV-cache* zodpovedajú empiricky overeným vlastnostiam architektúry Transformerov.
* **Analógie / modely (`S2`/`S3`):** Hranica 2–4 úloh na reláciu a odhad zlomu pri ~15 000 tokenoch predstavujú praktické inžinierske pravidlo (`S2`) odvodené z minimalizácie *attention dilution*.
* **Protipríklad / stena:** Rôzne modely v dátových centrách využívajú odlišné modifikácie mechanizmu pozornosti (*Sliding Window Attention*, *GQA*, *MLA*, *attention sinks*), takže presný bod zlomu sa môže medzi modelmi líšiť; pri jednoduchých syntaktických úpravách udrží model konzistenciu aj počas dlhšej relácie.
