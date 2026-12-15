# Nástroje pro digitální produktivitu (NDP) – Osobní portfolio

**Autor:** Filip Reichl  
**Akademický rok:** 2026/2027  

## O tomto repozitáři
Tento repozitář slouží jako strukturované portfolio praktických výstupů vytvořených v rámci vysokoškolského předmětu **Nástroje pro digitální produktivitu**. Cílem předmětu je zvládnutí moderních nástrojů pro tvorbu odborných dokumentů, prezentací, datovou analýzu, automatizaci, verzování kódu a odpovědné využívání generativní umělé inteligence.

Repozitář je uspořádán do samostatných složek podle tematických kapitol. Každá kapitola obsahuje vlastní soubor **`README.md`** se stručným popisem obsahu, použitých postupů a návodem, jak spustit nebo znovu vytvořit příslušné výstupy.

---

## Přehled kapitol a výstupů

| Složka | Téma kapitoly | Hlavní výstupy v repozitáři | Použité nástroje |
| :--- | :--- | :--- | :--- |
| `01-zaklady-a-dokumenty/` | Struktura dokumentů a typografie | Vyplněné pracovní listy (`.docx`, `.pdf`) | MS Word |
| `02-prezentace/` | Tvorba odborné prezentace | Prezentace *OpenFront* (`.pdf`) a podklady | HTML/CSS, PDF |
| `03-analyza-dat-python/` | Čištění dat a vizualizace | Skript `latence_analyza.py`, data `Latence.csv`, protokol (`.pdf`) | Python (`pandas`, `matplotlib`) |
| `04-power-bi/` | Business Intelligence a datový model | Model `DataShop_02_final.pbix` a vyhodnocení (`.pdf`) | Power BI Desktop, DAX |
| `05-latex-a-markdown/` | Technická sazba a dokumentace | Zdrojové kódy `cviceni.tex`, `derivace_projekt.tex`, `muj-projekt.md` a PDF | LaTeX (`XeLaTeX`), Markdown |
| `06-powershell/` | Automatizace v příkazové řádce | Skript `ukoly_powershell.ps1` | Windows PowerShell |
| `07-git/` | Verzování a spolupráce v Gitu | Postup řešení větví a merge konfliktu (`git_postup_a_reseni.md`) | Git, GitHub |
| `08-dms/` | Sdílení, oběh a správa dokumentů | Návrh RBAC rolí, metadat a workflow (`dms_navrh_a_cviceni.md`) | DMS / Cloud, Git |
| `11-ai-scenare/` | Praktické scénáře využití AI | Iterace promptů, ověřovací matice, validace kódu (`ai_prakticke_scenare.md`) | Generativní AI (LLM) |

---

## Rychlý přehled spustitelných výstupů

* **Analýza dat v Pythonu (`03-analyza-dat-python/`):**
  ```bash
  cd 03-analyza-dat-python
  pip install pandas matplotlib
  python latence_analyza.py
  ```
* **Sazba dokumentů v LaTeXu (`05-latex-a-markdown/`):**
  ```bash
  cd 05-latex-a-markdown
  xelatex derivace_projekt.tex
  ```
* **Automatizační skripty (`06-powershell/`):**
  ```powershell
  cd 06-powershell
  .\ukoly_powershell.ps1
  ```
