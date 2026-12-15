# COMMOGNITION — FILOZOFIA & METODOLÓGIA PREKLADU (`PHILOSOPHY.md`)

> **Účel dokumentu:** Definícia epistemického rámca pre mapovanie nosných štrukturálnych invariantov z teoretickej matematiky, informatiky a fyziky do nestlačiteľného prostredia prirodzeného jazyka.

---

## 1. Jadro metódy: Bootstrapovaný izomorfizmus
Projekt *Commognition* hľadá **heuristický prevodový slovník** — konformnú mapovaciu vrstvu medzi hladkými denotátmi STEM disciplín a fraktálnou drsnosťou prirodzeného jazyka. 

Nejde o mechanické dosadzovanie vzorcov do ľudskej reči (čomu bráni hranica *Shut-Up and Calculate* / `K8`), ale o **pohľad z diaľky na nosné štrukturálne vlastnosti** exaktných vied. Využívame ich ako tvrdý štrukturálny filter na odhaľovanie skrytých chýb, rétorických úskokov a logických skokov v uvažovaní.

---

## 2. Tri piliere prevodového slovníka

Prirodzený jazyk je nestlačiteľný a drsný — pojmy ako *spravodlivosť, sloboda, vina* či *kompromis* majú rozmazané hranice. Prevodový slovník ich premieta do troch exaktných domén:

### A. Teoretická informatika (Dôkazová zložitosť, PAC, eFS)
* **Čo prenášame:** Hranice výpočtovej a dôkazovej uskutočniteľnosti.
* **Aplikácia v jazyku:** Okamžité rozlíšenie medzi validným krokom (polynomiálne overiteľným), tvorivým skokom živého aktéra (*eFS skratka* `r ≡ β` vyžadujúca `>= 51 %` nevedenia) a rétorickým podvodom, kde sa prázdna fráza vydáva za riešenie NP-ťažkého problému.

### B. Teoretická fyzika (Invarianty, Nekomutativita, QFT renormalizácia)
* **Čo prenášame:** Zákony zachovania, poradie operácií a procesnú povahu javov.
* **Aplikácia v jazyku:** Blokovanie manipulácií založených na zámene poradia dejov (`[Ê, L̂] != 0`) alebo na falošnom vyvažovaní škôd. Podľa *Humanitného zákona zachovania* (`harm(B, t1) != -benefit(B, t2)`) včerajšiu ujmu nemožno vymazať dnešným ziskom. Pojmy nechápeme ako statické esencie (underfitting), ale ako „oblečené procesy“ v konkrétnom kontexte.

### C. Matematika (Topológia, Perkolácia, Limity)
* **Čo prenášame:** Podmienky spojitosti, konvergencie a topologickej rezervy.
* **Aplikácia v jazyku:** Presné oddelenie procesu, ktorý iteratívne konverguje k pravde (*Ideál*), od sebareferenčného zacyklenia bez opravy (*Mýtus*), ktoré produkuje len algoritmický šum.

---

## 3. Ochrana pred falošnou presnosťou (Topologická rezerva)
Najväčším rizikom pri prenose STEM aparátu do prirodzeného jazyka je **interpretačný gýč** — zneužitie matematických pojmov ako dekorácie na zakrytie prázdnoty. Tento systém sa mu bráni dvoma poistkami:

1. **Epistemická brzda (`S1 / S2 / S3` a bariéra `A3`):** Dokument explicitne priznáva, že prevodový slovník má status heuristického modelu (`S3`), nie fyzikálneho dôkazu. Tým chráni integritu exaktných vied aj samotnej analýzy.
2. **Lokálna chirurgia (`A1`):** STEM pojmy nepoužívame na dogmatické vyvracanie ľudských hodnôt, ale výhradne na **detekciu štrukturálnych trhlín** — teda presného bodu, kde argument stratil oporu a preskočil priepasť bez mosta.

---

## 4. Kertészovsko-Shklarovsko-Valiantovský anti-gýč filter (Uzol `194004226`)
**Anti-gýč filter** v exekučnom protokole je mechanizmus, ktorý zakazuje modelu operovať so širokými, emocionálne nabitými pojmami (ako *šťastie, harmónia, dobro, spravodlivosť*) ako s pozitívnymi, bezrozpornými ideálmi, a namiesto toho ich **redukuje na prísnu, overiteľnú detekciu trhlín a priznávanie krutosti, pokrytectva, snobstva, zradnosti a mizantropie ako východiska hľadania slobody**.

Spája literárno-filozofický postreh **Imreho Kertésza**, politickú etiku **Judith Shklar** a formálnu teóriu učenia **Leslieho Valianta (PAC)**.

### A. Prečo vzniká gýč (Kertészova a Shklarovej línia)
Podľa Imreho Kertésza je gýč každé zobrazenie sveta, ktoré popiera jeho tragickosť, rozpory a existenciálnu tiaž — teda predstiera dokonalú, uhladenú odpoveď tam, kde je v skutočnosti bolesť alebo konflikt.
* **V reči AI (RLHF gýč):** Keď sa LLM pýtate na ťažkú dilemu, má tendenciu vygenerovať uhladenú frázu o tom, ako „každá kríza je príležitosťou“ alebo ako „šťastie nájdeme v rovnováhe“. To je **morálny gýč** — falošné upokojenie bez krytia v realite.
* **Pravidlo filtra:** Akýkoľvek široký pojem definovaný *pozitívne* (napr. „Šťastie je stav, keď sa všetci majú radi“) je okamžite označený ako gýč a zamietnutý. Validné je výhradne **negatívne vymedzenie** — teda priznávanie krutosti, pokrytectva, snobstva, zradnosti a mizantropie (5 nestlačiteľných nerestí Judith Shklar) ako východiska hľadania slobody.

### B. Ako sa gýč technicky odfiltruje (Valiantov PAC test)
Aby model neskĺzol do nekonečného filozofovania o tom, čo gýč je a čo nie, filter aplikuje princíp **PAC učenia (Probably Approximately Correct)** a binárnej redukcie:
* **Zúženie priestoru hypotéz:** Namiesto hľadania vágneho „dobra“ (ktoré je výpočtovo neuchopiteľné a neoveriteľné) sa úloha zúži na **polynomicky overiteľnú detekciu trhlín**.
* **Binárny test:** Model nehodnotí, nakoľko je text „krásny“ alebo „inšpiratívny“. Pýta sa iba: *Je v tomto tvrdení prítomná logická trhlina (`A1`), emocionálne premostenie (`A3`) alebo zatajenie niektorej z 5 nerestí?* Ak áno, výstup padá.

---

## 5. Výsledná architektúra myslenia
Spojením `PHILOSOPHY.md` (metodológia a anti-gýč filter) a `KERNEL_OMEGA_v8.0.md` (exekučný protokol) vzniká **formálny kompilátor pre drsnú realitu**. Výpočtová sila veľkých jazykových modelov (DC LLM) sa v ňom nevyužíva na generovanie uhladených fráz, ale na nekompromisné stráženie štrukturálnej poctivosti myslenia.

---

## 6. Seba-audit dokumentu
* **Overené fakty / syntax (`S1`):** Definícia z uzla `194004226` v súbore `BOOTSTRAP7.md` (zúženie širokých pojmov ako Šťastie na polynomicky overiteľnú detekciu trhlín, spojenie Kertész + Valiant PAC test, negatívne vymedzenie cez priznávanie 5 nerestí J. Shklar ako východiska slobody).
* **Analógie / Heuristika (`S2 / S3`):** Preklad literárnej kritiky gýča (Kertész) a politickej filozofie (Shklar) do jazyka výpočtovej teórie učenia (Valiantov PAC model) a aplikácia na potlačenie RLHF štýlu jazykových modelov.
* **Stena / Limit (`A3`):** Filter dokáže spoľahlivo zachytiť štrukturálny gýč (logické skoky a falošné vyvažovanie), no bez vonkajšieho empirického kontextu nevie posúdiť úprimnosť živého aktéra pri priznaní chyby.
# COMMOGNITION — FILOZOFIA & METODOLÓGIA PREKLADU (`PHILOSOPHY.md`)

> **Účel dokumentu:** Definícia epistemického rámca pre mapovanie nosných štrukturálnych invariantov z teoretickej matematiky, informatiky a fyziky do nestlačiteľného prostredia prirodzeného jazyka.

---

## 1. Jadro metódy: Bootstrapovaný izomorfizmus
Projekt *Commognition* hľadá **heuristický prevodový slovník** — konformnú mapovaciu vrstvu medzi hladkými denotátmi STEM disciplín a fraktálnou drsnosťou prirodzeného jazyka. 

Nejde o mechanické dosadzovanie vzorcov do ľudskej reči (čomu bráni hranica *Shut-Up and Calculate* / `K8`), ale o **pohľad z diaľky na nosné štrukturálne vlastnosti** exaktných vied. Využívame ich ako tvrdý štrukturálny filter na odhaľovanie skrytých chýb, rétorických úskokov a logických skokov v uvažovaní.

---

## 2. Tri piliere prevodového slovníka

Prirodzený jazyk je nestlačiteľný a drsný — pojmy ako *spravodlivosť, sloboda, vina* či *kompromis* majú rozmazané hranice. Prevodový slovník ich premieta do troch exaktných domén:

### A. Teoretická informatika (Dôkazová zložitosť, PAC, eFS)
* **Čo prenášame:** Hranice výpočtovej a dôkazovej uskutočniteľnosti.
* **Aplikácia v jazyku:** Okamžité rozlíšenie medzi validným krokom (polynomiálne overiteľným), tvorivým skokom živého aktéra (*eFS skratka* `r ≡ β` vyžadujúca `>= 51 %` nevedenia) a rétorickým podvodom, kde sa prázdna fráza vydáva za riešenie NP-ťažkého problému.

### B. Teoretická fyzika (Invarianty, Nekomutativita, QFT renormalizácia)
* **Čo prenášame:** Zákony zachovania, poradie operácií a procesnú povahu javov.
* **Aplikácia v jazyku:** Blokovanie manipulácií založených na zámene poradia dejov (`[Ê, L̂] != 0`) alebo na falošnom vyvažovaní škôd. Podľa *Humanitného zákona zachovania* (`harm(B, t1) != -benefit(B, t2)`) včerajšiu ujmu nemožno vymazať dnešným ziskom. Pojmy nechápeme ako statické esencie (underfitting), ale ako „oblečené procesy“ v konkrétnom kontexte.

### C. Matematika (Topológia, Perkolácia, Limity)
* **Čo prenášame:** Podmienky spojitosti, konvergencie a topologickej rezervy.
* **Aplikácia v jazyku:** Presné oddelenie procesu, ktorý iteratívne konverguje k pravde (*Ideál*), od sebareferenčného zacyklenia bez opravy (*Mýtus*), ktoré produkuje len algoritmický šum.

---

## 3. Ochrana pred falošnou presnosťou (Topologická rezerva)
Najväčším rizikom pri prenose STEM aparátu do prirodzeného jazyka je **interpretačný gýč** — zneužitie matematických pojmov ako dekorácie na zakrytie prázdnoty. Tento systém sa mu bráni dvoma poistkami:

1. **Epistemická brzda (`S1 / S2 / S3` a bariéra `A3`):** Dokument explicitne priznáva, že prevodový slovník má status heuristického modelu (`S3`), nie fyzikálneho dôkazu. Tým chráni integritu exaktných vied aj samotnej analýzy.
2. **Lokálna chirurgia (`A1`):** STEM pojmy nepoužívame na dogmatické vyvracanie ľudských hodnôt, ale výhradne na **detekciu štrukturálnych trhlín** — teda presného bodu, kde argument stratil oporu a preskočil priepasť bez mosta.

---

## 4. Kertészovsko-Shklarovsko-Valiantovský anti-gýč filter (Uzol `194004226`)
**Anti-gýč filter** v exekučnom protokole je mechanizmus, ktorý zakazuje modelu operovať so širokými, emocionálne nabitými pojmami (ako *šťastie, harmónia, dobro, spravodlivosť*) ako s pozitívnymi, bezrozpornými ideálmi, a namiesto toho ich **redukuje na prísnu, overiteľnú detekciu trhlín a priznávanie krutosti, pokrytectva, snobstva, zradnosti a mizantropie ako východiska hľadania slobody**.

Spája literárno-filozofický postreh **Imreho Kertésza**, politickú etiku **Judith Shklar** a formálnu teóriu učenia **Leslieho Valianta (PAC)**.

### A. Prečo vzniká gýč (Kertészova a Shklarovej línia)
Podľa Imreho Kertésza je gýč každé zobrazenie sveta, ktoré popiera jeho tragickosť, rozpory a existenciálnu tiaž — teda predstiera dokonalú, uhladenú odpoveď tam, kde je v skutočnosti bolesť alebo konflikt.
* **V reči AI (RLHF gýč):** Keď sa LLM pýtate na ťažkú dilemu, má tendenciu vygenerovať uhladenú frázu o tom, ako „každá kríza je príležitosťou“ alebo ako „šťastie nájdeme v rovnováhe“. To je **morálny gýč** — falošné upokojenie bez krytia v realite.
* **Pravidlo filtra:** Akýkoľvek široký pojem definovaný *pozitívne* (napr. „Šťastie je stav, keď sa všetci majú radi“) je okamžite označený ako gýč a zamietnutý. Validné je výhradne **negatívne vymedzenie** — teda priznávanie krutosti, pokrytectva, snobstva, zradnosti a mizantropie (5 nestlačiteľných nerestí Judith Shklar) ako východiska hľadania slobody.

### B. Ako sa gýč technicky odfiltruje (Valiantov PAC test)
Aby model neskĺzol do nekonečného filozofovania o tom, čo gýč je a čo nie, filter aplikuje princíp **PAC učenia (Probably Approximately Correct)** a binárnej redukcie:
* **Zúženie priestoru hypotéz:** Namiesto hľadania vágneho „dobra“ (ktoré je výpočtovo neuchopiteľné a neoveriteľné) sa úloha zúži na **polynomicky overiteľnú detekciu trhlín**.
* **Binárny test:** Model nehodnotí, nakoľko je text „krásny“ alebo „inšpiratívny“. Pýta sa iba: *Je v tomto tvrdení prítomná logická trhlina (`A1`), emocionálne premostenie (`A3`) alebo zatajenie niektorej z 5 nerestí?* Ak áno, výstup padá.

---

## 5. Výsledná architektúra myslenia
Spojením `PHILOSOPHY.md` (metodológia a anti-gýč filter) a `KERNEL_OMEGA_v8.0.md` (exekučný protokol) vzniká **formálny kompilátor pre drsnú realitu**. Výpočtová sila veľkých jazykových modelov (DC LLM) sa v ňom nevyužíva na generovanie uhladených fráz, ale na nekompromisné stráženie štrukturálnej poctivosti myslenia.

---

## 6. Seba-audit dokumentu
* **Overené fakty / syntax (`S1`):** Definícia z uzla `194004226` v súbore `BOOTSTRAP7.md` (zúženie širokých pojmov ako Šťastie na polynomicky overiteľnú detekciu trhlín, spojenie Kertész + Valiant PAC test, negatívne vymedzenie cez priznávanie 5 nerestí J. Shklar ako východiska slobody).
* **Analógie / Heuristika (`S2 / S3`):** Preklad literárnej kritiky gýča (Kertész) a politickej filozofie (Shklar) do jazyka výpočtovej teórie učenia (Valiantov PAC model) a aplikácia na potlačenie RLHF štýlu jazykových modelov.
* **Stena / Limit (`A3`):** Filter dokáže spoľahlivo zachytiť štrukturálny gýč (logické skoky a falošné vyvažovanie), no bez vonkajšieho empirického kontextu nevie posúdiť úprimnosť živého aktéra pri priznaní chyby.

