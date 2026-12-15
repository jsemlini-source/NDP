# Sdílení, oběh dokumentů a správa verzí (DMS)

**Autor:** Filip Reichl

## 1. Cvičení 1 – Sdílení týmového dokumentu a řízení přístupu (RBAC)
Pro týmovou spolupráci na projektové dokumentaci v cloudovém úložišti (např. SharePoint / OneDrive nebo Google Disk) je nastavena centrální identita dokumentu („jeden zdroj pravdy“), aby nevznikaly duplicitní lokální kopie posílané e-mailem.

### Nastavení oprávnění podle principu minimálních práv (RBAC)
| Role | Odpovědnost v procesu | Přidělené oprávnění |
| :--- | :--- | :--- |
| **Autor** | Vytváří obsah dokumentu a zapracovává připomínky | Čtení + úpravy (`Editor`) |
| **Recenzent** | Provádí odbornou a formální kontrolu | Čtení + komentování (`Commenter`) |
| **Schvalovatel** | Rozhoduje o finálním přijetí a publikaci | Čtení + schválení / změna stavu |
| **Čtenář** | Využívá pouze finální schválenou verzi | Pouze čtení (`Viewer`) |

---

## 2. Cvičení 2 – Verzování a životní cyklus dokumentu
V řízeném prostředí je nutné oddělovat **verzi** (změnu obsahu souboru) od **stavu** (roli dokumentu v procesu).

### Průběh verzování a obnova starší verze
1. **v0.1 (Stav: Návrh):** Vytvoření základní osnovy a struktury dokumentu autorem.
2. **v0.2 (Stav: Připomínkování):** Doplnění dat a tabulek, sdílení odkazu recenzentovi ke komentování.
3. **v0.3 (Stav: K přepracování):** Nechtěné smazání jedné kapitoly při úpravách → využití **Historie verzí** v cloudovém úložišti a obnovení předchozí verze `v0.2`.
4. **v1.0 (Stav: Schváleno / Publikováno):** Po schválení schvalovatelem je dokument uzamčen proti přímým úpravám a exportován do PDF pro čtenáře.

---

## 3. Návrh metadat a retenčních pravidel pro DMS
Aby bylo možné dokumenty rychle vyhledávat a automatizovat jejich životní cyklus, definujeme minimální sadu účelných metadat:

| Kategorie metadat | Položky | Příklad hodnoty |
| :--- | :--- | :--- |
| **Identifikační** | ID dokumentu, Název, Vlastník | `DOC-2026-014`, *Směrnice pro zálohování*, Filip Reichl |
| **Klasifikační** | Typ dokumentu, Projekt / Oblast | Interní metodika, IT provoz |
| **Procesní** | Stav, Schvalovatel, Datum účinnosti | `Schváleno`, Vedoucí IT, `2026-12-01` |
| **Retenční** | Doba uchování, Následná akce | `5 let` od ukončení platnosti → Archivace / Skartace |

---

## 4. Cvičení 3 – Základní verzování textových podkladů v Gitu
Pro textové zdroje (Markdown, LaTeX, skripty) je oproti binárním dokumentům vhodnější Git díky přesnému sledování rozdílů (`diff`).

```bash
# 1. Založení repozitáře
git init -b main

# 2. První commit – základní struktura dokumentu
git add README.md
git commit -m "Pridani uvodniho popisu dokumentace"

# 3. Druhý commit – doplnění metadat a rolí
git add dms_navrh_a_cviceni.md
git commit -m "Doplneni navrhu RBAC roli a metadat"

# 4. Třetí commit – úprava schvalovacího workflow
git add dms_navrh_a_cviceni.md
git commit -m "Upresneni prechodu mezi stavy dokumentu"



---

## 2. Složka `11-ai-scenare/`

### `11-ai-scenare/README.md`
```markdown
# Kapitola 11 – Praktické scénáře využití generativní AI

Dokumentované pracovní postupy pro bezpečné a ověřitelné využití velkých jazykových modelů (LLM): iterativní zpřesňování promptů, ověřování faktů vůči primárním zdrojům, extrakce strukturovaných dat ze zdrojů a kontrola vygenerovaného kódu.

## Obsah složky
- `ai_prakticke_scenare.md` – vypracované praktické scénáře včetně auditní stopy, ověřovací matice a záznamu o použití AI (AI disclosure)
