# Farbtyp-Analyse – Style-Assistent

Selbstständige Arbeit AI Operations (FHNW, HS26) – Helin Koyuncu

REST-API, die aus **Haarfarbe, Augenfarbe, Hautunterton und Schmuckpräferenz** den Farbtyp
(Frühling / Sommer / Herbst / Winter) bestimmt und eine passende Farbpalette mit Farbcodes,
zu meidende Farben sowie Lippenstift- und Schmuckempfehlungen zurückgibt.

## Funktionsweise

Zwei Scores werden aus den Eingaben berechnet:

| Score | Quelle | positiv | negativ |
|---|---|---|---|
| Temperatur | Unterton (±3), Schmuck (±2), Haar, Augen | warm | kühl |
| Tiefe | Haar, Augen | dunkel | hell |

|        | hell     | dunkel |
|--------|----------|--------|
| warm   | Frühling | Herbst |
| kühl   | Sommer   | Winter |

## Projektstruktur

```
farbtyp-analyse/
├── Code/
│   ├── __init__.py
│   ├── farbtyp.py      # Business-Logik (Regeln, Paletten)
│   └── main.py         # FastAPI-App (API-Endpunkt)
├── tests/test_api.py   # automatische Tests (pytest)
├── api_test.ipynb      # Notebook: API aufrufen (lokal / render.com)
├── requirements.txt
└── .gitignore
```

## 1. DevOps lokal (VS Code)

```bash
python -m venv .venv
.\.venv\Scripts\activate          # Windows PowerShell
# source .venv/bin/activate       # macOS
pip install -r requirements.txt
uvicorn Code.main:app --reload
```

Danach im Browser: http://127.0.0.1:8000/docs → `POST /farbtyp-analyse` → *Try it out* → *Execute*

Beispiel-Eingabe:

```json
{"haarfarbe": "dunkelbraun", "augenfarbe": "dunkelbraun", "unterton": "warm", "schmuck": "Gold"}
```

Tests (optional): `pip install pytest httpx` und dann `python -m pytest`

## 2. DevOps Cloud (GitHub + render.com)

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<DEIN-GITHUB-NAME>/farbtyp-analyse.git
git push -u origin main
```

render.com → New → Web Service → Repository `farbtyp-analyse` wählen:

| Feld | Wert |
|---|---|
| Branch | `main` |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn Code.main:app --host 0.0.0.0 --port $PORT` |
| Instance Type | Free |

Danach: `https://farbtyp-analyse.onrender.com/docs` (Name je nach render-URL).
Hinweis: Die Free-Instanz schläft nach Inaktivität ein – der erste Aufruf dauert dann ca. 30–60 Sekunden.
