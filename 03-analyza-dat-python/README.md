# Kapitola 3 – Zpracování dat a vizualizace (Latence.csv)

Mini-projekt zaměřený na čištění naměřených dat o odezvě webové služby (`RAW -> CLEAN -> OUTPUT`), výpočet základních metrik (medián, průměr, chybovost) a tvorbu přehledových grafů.

## Obsah složky
- `Latence.csv` – vstupní data o požadavcích a latenci
- `latence_analyza.py` – reprodukovatelný skript v Pythonu (`pandas`, `matplotlib`)
- `NDP_Kapitola_3_mini_projekt_Latence.docx` / `.pdf` – kompletní analytický protokol s grafy a dashboardem

## Jak spustit analýzu
Vyžaduje Python 3.10+ s knihovnami `pandas` a `matplotlib`:
```bash
pip install pandas matplotlib
python latence_analyza.py
