import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# 1. Načtení původního souboru (vrstva RAW zůstává beze změny)
df_raw = pd.read_csv("Latence.csv", sep=";")
print("Počet řádků před čištěním:", len(df_raw))

# 2. Čištění a transformace (RAW -> CLEAN)
df = df_raw.copy()
df["cas"] = pd.to_datetime(df["čas"], format="%d.%m.%Y %H:%M")
df["verze_clean"] = df["verze"].astype(str).str.strip().str.lower()
df["tym"] = df["tým"].astype(str).str.strip()
df["endpoint"] = df["endpoint"].astype(str).str.strip()

def preved_latenci_na_ms(hodnota):
    if pd.isna(hodnota):
        return np.nan
    text = str(hodnota).strip().lower()
    if text in ("", "nan"):
        return np.nan
    if text.endswith("ms"):
        return float(text[:-2].strip())
    if text.endswith("s"):
        return float(text[:-1].strip()) * 1000.0
    return float(text)

df["latency_raw_ms"] = df["latence"].apply(preved_latenci_na_ms)
# Fyzicky nemožné hodnoty (0 ms a -12 ms) označíme jako NaN, řádek ale ponecháme pro počty chyb
df["latency_ms"] = df["latency_raw_ms"].where(df["latency_raw_ms"] > 0, np.nan)
df["stav"] = df["stav"].astype(int)
df["error_flag"] = (df["stav"] >= 400).astype(int)
df["casovy_usek"] = df["cas"].dt.floor("30min").dt.strftime("%H:%M")

# Odstranění duplicitního řádku (10:30, v2, B, /search, 210 ms, 200)
df_clean = df.drop_duplicates(
    subset=["cas", "verze_clean", "tym", "endpoint", "latency_raw_ms", "stav"]
).copy()

print("Počet řádků po čištění:", len(df_clean))
print("Počet validních měření latence:", df_clean["latency_ms"].notna().sum())

# Export čisté tabulky CLEAN
sloupce_vystup = ["cas", "verze_clean", "tym", "endpoint", "latency_ms", "stav", "error_flag", "casovy_usek"]
df_clean[sloupce_vystup].to_csv("Latence_clean.csv", sep=";", index=False, encoding="utf-8-sig")

# 3. Souhrnné metriky před grafem
souhrn_verze = df_clean.groupby("verze_clean").agg(
    pocet_pozadavku=("stav", "count"),
    validni_latence=("latency_ms", "count"),
    median_ms=("latency_ms", "median"),
    prumer_ms=("latency_ms", "mean"),
    min_ms=("latency_ms", "min"),
    max_ms=("latency_ms", "max"),
    pocet_chyb=("error_flag", "sum"),
    podil_chyb_pct=("error_flag", lambda s: round(s.mean() * 100, 1)),
).reindex(["v1", "v2", "v3"])

print("\n--- Souhrn podle verze ---")
print(souhrn_verze)

# 4. Vizualizace: Boxplot latence podle verze
fig, ax = plt.subplots(figsize=(7, 4), dpi=150)
data_box = [df_clean.loc[df_clean["verze_clean"] == v, "latency_ms"].dropna() for v in ["v1", "v2", "v3"]]
ax.boxplot(data_box, labels=["v1", "v2", "v3"])
ax.axhline(200, color="red", linestyle="--", label="Limit 200 ms")
ax.set_title("Rozdělení latence podle verze aplikace (ms)")
ax.set_ylabel("Latence (ms)")
ax.legend()
plt.tight_layout()
plt.savefig("graf1_boxplot_verze.png")
plt.close()
