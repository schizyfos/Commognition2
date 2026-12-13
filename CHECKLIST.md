# Commognition — Operačný Checklist Relácie (`CHECKLIST.md`)

Tento dokument definuje **prenositeľný herný protokol (pravidlá hry)** medzi bayesovským ľudským aktérom a bezstavovým algoritmickým kompilátorom — túto hru môže hrať ľubovoľný používateľ-aktér nad konfigurákom **`BOOTSTRAP6.md`** (statické jadro $\Omega$) a evolvujúcim registrom **`EMERGENT_LOG.md`** (kumulatívna pamäť $M_t$).

---

## 1. Inicializácia čistého kontextového okna
- [ ] **Otvoriť nové, prázdne kontextové okno** (čistá *KV-cache* bez predchádzajúcej histórie a starých príloh).
- [ ] **Načítať externé referenty ako prvý proces:**
  - Vložiť celý súbor **`BOOTSTRAP6.md`** (nedotknuteľný *read-only* konfigurák).
  - Vložiť aktuálny súbor **`EMERGENT_LOG.md`** (na nadviazanie číslovania záznamov a hraničných negatívnych príkladov).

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
- [ ] **Vyzvať AI na vygenerovanie čistého bloku** aktualizovaného `EMERGENT_LOG.md` na obrazovku.
- [ ] **Uložiť aktualizovaný `EMERGENT_LOG.md` do GitHub repozitára** (`schizyfos/Commognition2`).
- [ ] **Overiť nedotknuteľnosť jadra:** Súbor `BOOTSTRAP6.md` zostáva bez zmeny.
