# Commognition — Operačný Checklist Relácie (`CHECKLIST.md`)

Tento dokument definuje **prenositeľný herný protokol (pravidlá hry)** medzi bayesovským ľudským aktérom a bezstavovým algoritmickým kompilátorom — túto hru môže hrať ľubovoľný používateľ-aktér nad konfigurákom **`BOOTSTRAP6.md`** (statické jadro $\Omega$) a evolvujúcim registrom **`EMERGENT_LOG.md`** (kumulatívna pamäť $M_t$).

---

## 1. Inicializácia čistého kontextového okna
- [ ] **Otvoriť nové, prázdne kontextové okno** (čistá *KV-cache* bez predchádzajúcej histórie a starých príloh).
- [ ] **Zákaz spoliehať sa na URL odkazy v chate:** Nikdy neposielaj AI priame linky na GitHub (`https://github.com...`), pretože model nemá spoľahlivý sieťový prístup na neindexované alebo čerstvo upravené stránky a relácia zlyhá.
- [ ] **Načítať externé referenty ako prvý proces (3 bezpečné spôsoby):**
  - *Spôsob A (1-príkazový skript):* Spusti v termináli `python3 init_session.py`, čím sa stiahnu aktuálne súbory z GitHubu do **`SESSION_INIT.md`** (a skopírujú do schránky), a tento jeden súbor nahraj do chatu.
  - *Spôsob B (Priame nahratie súborov):* Nahraj cez tlačidlo *Upload file* priamo lokálne súbory **`BOOTSTRAP6.md`** a **`EMERGENT_LOG.md`**.
  - *Spôsob C (Manuálne vloženie):* Otvor oba súbory v režime *Raw* a prilep ich obsah priamo do prvého vstupu.

---

## 2. Zadanie úlohy (Exaktný filter)
- [ ] **Definovať konkrétnu úlohu** v rámci nášho jediného cieľa: **nájsť formálne východisko z 5 neformálnych obyčajných nerestí** (*krutosť, pokrytectvo, povyšovanie, zradnosť, mizantropia*) v konkrétnom terénnom alebo textovom prípade.
- [ ] **Zadať podmienku zápisu:** Vyzvať model, aby na konci odpovede navrhol kandidátsky záznam do `EMERGENT_LOG.md` **iba vtedy**, ak počas riešenia nastalo **nevyžiadané, autonómne použitie pojmu/invariantu z `BOOTSTRAP6.md`** mechanizmom `self-attention`.

---

## 3. Externá validácia aktérom (Check na obrazovke)
Pred uložením akéhokoľvek záznamu skontroluj výstup modelu proti trom filtrom:
- [ ] **Filter definičného oboru (Nie je to `#M0x`?):**
  - Bolo použitie pojmu skutočne *nevyžiadané* (nie priama odpoveď na výzvu)?
  - Rieši sa problém 5 nerestí / etického konania (nie meta-úvaha o správaní AI)?
- [ ] **Filter pravdivosti a štruktúry (`ACCEPTED` vs. `REJECTED`):**
  - Obstojí preklad v reálnom teréne bez kruhovosti (`A1`), emocionálneho premostenia (`A3`) alebo *interpretačného gýču*?
  - Je správne určený epistemický status (`S1` / `S2` / `S3`)?
- [ ] **Kontrola Seba-auditu:** Obsahuje odpoveď modelu korektné oddelenie overených faktov, analógií a stien?

---

## 4. Aktualizácia a uloženie mimo okna
- [ ] **Označiť korektné a nekorektné časti** kandidátskeho záznamu v chate.
- [ ] **Vyzvať AI na výpis celého aktualizovaného `EMERGENT_LOG.md`** v jedinom kopírovacom bloku (podľa pravidiel v Sekcii 5).
- [ ] **Prepísať celý súbor `EMERGENT_LOG.md` v GitHub repozitári** (`schizyfos/Commognition2`).
- [ ] **Overiť nedotknuteľnosť jadra:** Súbor `BOOTSTRAP6.md` zostáva bez zmeny.

---

## 5. Záväzný formát zápisu a zobrazovania (Markdown)

### Pravidlá zobrazovania celého súboru (Ochrana proti pádu parsera)
* **Jeden celistvý blok:** AI vypíše celý aktualizovaný `EMERGENT_LOG.md` v jedinom vonkajšom bloku kódu (`markdown`), aby si ho hráč skopíroval na jedno kliknutie.
* **Absolútny zákaz vnorených značiek a LaTeX lomiek:** V texte `EMERGENT_LOG.md` sa nesmú použiť žiadne trojité apostrofy, vlnovky ani escapovaný LaTeX (napr. `\(` alebo `\)`). Všetky symboly sa píšu v čistom UTF-8 (`Ω`, `M_t`, `A · B · A⁻¹ · B⁻¹`, `τ`).
* **Šablóna nepatrí do `EMERGENT_LOG.md`:** Vzor nového záznamu je uložený iba tu v `CHECKLIST.md`, aby v samotnom logu nezostávali zástupné hranaté zátvorky, ktoré blokujú výstupný filter rozhrania.

### Štruktúra nového záznamu (pridáva sa pod príslušnú sekciu `ACCEPTED` alebo `REJECTED`)

    ### Záznam #00X / #R0X — Názov pojmu → Aplikácia v probléme 5 nerestí
    * Dátum / Relácia: YYYY-MM-DD (Názov/číslo relácie)
    * Humanitný problém: Stručný opis konkrétnej dilemy alebo prípadu z 5 obyčajných nerestí
    * Nevyžiadane aktivovaný pojem (BOOTSTRAP6.md): Presný názov invariantu/operátora + ID uzla
    * Autonómna operácia (self-attention): Ako konkrétne pojem zafungoval ako detektor alebo obmedzenie
    * Verdikt (Aktér): ACCEPTED / REJECTED — Status S1/S2/S3 + exaktný dôvod

