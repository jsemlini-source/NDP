# Praktické scénáře využití AI v digitální produktivitě

**Autor:** Filip Reichl

---

## Scénář 1 – Iterativní zpřesňování promptu (REST API testovací případy)

### Vstupní minispecifikace
- `POST /users` – tělo `{name: string, email: string}` → `201: user created`, `400: validation error`, `409: email already exists`
- `GET /users/{id}` → `200: user object`, `404: user not found`

### Vývoj promptů (v1 → v2 → v3)
* **Prompt v1 (záměrně vágní):** *„Napiš testy pro toto API.“*
  * **Co model neoprávněně doplnil:** Vymyslel konkrétní technologii (`Python + pytest`), pevnou adresu `http://localhost:8000` a pravidla pro formát e-mailu nebo prázdné řetězce, které ve specifikaci vůbec nejsou.
* **Prompt v2 (strukturovaný):** Přidán zákaz vymýšlet nové endpointy a pole, rozdělení na *happy path*, *validaci* a *chybové stavy* a požadavek na tabulkový výstup s vazbou na specifikaci.
* **Prompt v3 (s kontrolou nejistot):** Doplněno pravidlo označit chybějící informace jako *„nelze určit ze specifikace“* a vypsat závěrečnou sekci *„Nejistoty a chybějící specifikace“*.

### Ukázka výstupu po aplikaci Promptu v3
| ID | Endpoint | Vstup / předpoklad | Očekávaný status | Opora ve specifikaci | Poznámka |
| :--- | :--- | :--- | :---: | :--- | :--- |
| TC-01 | `POST /users` | Platný objekt `{name, email}` (unikátní) | `201` | `POST /users -> 201` | Happy path |
| TC-02 | `POST /users` | Existující `email` v systému | `409` | `409: email already exists` | Chybový stav |
| TC-03 | `POST /users` | Prázdný řetězec `name: ""` | `400` (?) | Nelze určit ze specifikace | Chybí pravidlo min. délky |
| TC-04 | `GET /users/{id}` | Neexistující `id` uživatele | `404` | `GET /users/{id} -> 404` | Chybový stav |

**Reflexe:** Největší dopad mělo explicitní omezení (*„nevymýšlej neexistující pravidla“*) a povinná sekce nejistot. Model přestal vydávat běžné vývojářské konvence za závaznou specifikaci a místo toho upozornil na chybějící validační pravidla.

---

## Scénář 2 – Research a ověřování faktů (AI Act – Článek 4)

**Úkol:** Ověřit tvrzení z prvotního návrhu AI (baseline) k požadavku na AI gramotnost (*AI literacy*) podle nařízení EU 2024/1689 (AI Act).

### Evaluační matice vůči primárním zdrojům
| Tvrzení z baseline návrhu AI | Ověření | Primární zdroj | Poznámka z kontroly |
| :--- | :---: | :--- | :--- |
| Každý zaměstnanec musí získat státem uznávaný certifikát AI gramotnosti. | **Nepodporuje** | EK – *AI Literacy Q&A* | Nařízení neukládá povinnost plošné certifikace ani konkrétní zkoušky. |
| Povinnost se vztahuje na poskytovatele (*providers*) a zavádějící subjekty (*deployers*) AI systémů. | **Podporuje** | Nařízení (EU) 2024/1689, čl. 4 | Odpovídá přesnému znění článku 4 AI Act. |
| Organizace musí zohlednit technické znalosti, zkušenosti a kontext použití AI. | **Podporuje** | Nařízení (EU) 2024/1689, čl. 4 | Úroveň opatření je přiměřená kontextu a cílové skupině. |
| Povinnost zajišťovat AI gramotnost se uplatňuje od 2. února 2025. | **Podporuje** | Čl. 113 AI Act / EK Q&A | Část týkající se obecných ustanovení a zakázaných praktik platí od 2. 2. 2025. |

---

## Scénář 3 – Práce s vlastními dokumenty (Source-Grounded extrakce)

Na základě tří vstupních souborů (`A_Zadani.txt`, `B_API.txt`, `C_Odevzdani.txt`) byl vytvořen strukturovaný JSON přehled bez doplňování externích znalostí:

```json
{
  "deliverables": ["CLI nástroj", "PDF zpráva", "Git repozitář", "README", "testy"],
  "language": "Python 3.12",
  "input_schema": ["id", "timestamp", "value", "status"],
  "mandatory_fields": ["id", "timestamp", "value"],
  "deadline": "2026-11-30 23:59",
  "unknowns": [
    "knihovna pro tvorbu CLI rozhraní (např. argparse vs. click)",
    "validační pravidla pro sloupec status",
    "minimální pokrytí kódu testy"
  ]
}
