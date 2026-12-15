# COMMOGNITION — PREVÁDZKOVÝ & CI/CD MANUÁL (`OPS.md`)

> **Účel dokumentu:** Inžinierske invarianty, automatizácia stromu poznatkov a správa korpusu v repozitári `schizyfos/Commognition2` (zdroj: https://substack.com).

---

## 1. Architektúra & Inžinierske Invarianty (ŠtrukturálnyStrom)
* **Quine CI/CD Pipeline:** `.github/workflows/quine.yml` spúšťa každú hodinu (`0 * * * *`) skript `build_tree.py`, generuje `README.md` a kompiluje ho cez `markmap-cli` do `index.html`.
* **Nedotknuteľný invariant:** Nikdy nenahrádzať `index.html` zjednodušeným vlastným HTML (ochrana proti stratovej kompresii / RAID 0). Zmeny robiť výlučne v `build_tree.py` a `README.md`.
* **Ergonómia paginácie:** `CHUNK_SIZE = 10` (prvých 10 najnovších uzlov v sekcii je rozbalených, zvyšok v očíslovaných podvetvách `11–20` s 2-úrovňovým akordeónom).

---

## 2. Zaraďovanie nových článkov (Substack → Strom)
* **Syntax perexu:** Začiatok perexu (podnadpisu) na Substacku uvádzať striktne v tvare:
  `Sekcia: <Názov>`
* **Povolené sekcie:** `Prepájanie`, `Slovník`, `Kalibrácia`, `Naučiteľnosť`, `Zovšeobecňovanie`, `Testovanie`, `Štruktúrovanie`.
* **Obídenie cache:** Proxy cache sa pri aktualizácii obchádza parametrom `?nocache=<timestamp>`.

---

## 3. Extrakčný príkaz v Ubuntu (`posts/`)
Pre zlúčenie ľubovoľnej vetvy z HTML exportu do čistého `.txt` bez značiek:

```bash
for f in <zoznam_html_suborov>; do echo -e "\n\n=== \(f ===\n"; sed 's/<[^>]*>//g' "\)f"; done > vetva.txt
```

---

## 4. Stav sémantického spracovania korpusu (192 uzlov)
* `[HOTOVO + AUDIT]` **Štruktúrovanie** (11 + 192935063)
* `[HOTOVO + AUDIT]` **Kalibrácia** (26 + 192185456, 193949082, 194405969)
* `[HOTOVO + AUDIT]` **Testovanie** (17 + 192295481, 194004226, 226017867)
* `[HOTOVO + AUDIT]` **Slovník** (38 + 193769675 — z `BOOTSTRAP2.md` v2.1)
* `[HOTOVO + AUDIT]` **Naučiteľnosť** (7 + 191739255, 194288105 + Dávka A: 16 uzlov 188776012–191665101)
* `[HOTOVO + AUDIT]` **Zovšeobecňovanie** (7 + 192291916, 194288705)
* `[HOTOVO + AUDIT]` **Prepájanie** (52 uzlov — z `BOOTSTRAP3.md` v3.0)
* `[HOTOVO + AUDIT]` **Naučiteľnosť — Dávka B** (12 uzlov: 191739255–226017867)
* `[HOTOVO + AUDIT]` **Kalibrácia jadra v7.0 / v8.0** (Anti-RLHF operátory & rozdelenie na `KERNEL`, `PHILOSOPHY`, `OPS`)
