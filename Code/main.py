"""
FastAPI-App: stellt die Farbtyp-Analyse als REST-API zur Verfügung.

Lokal starten:   uvicorn Code.main:app --reload
render.com:      uvicorn Code.main:app --host 0.0.0.0 --port $PORT
Doku/Test:       http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI
from pydantic import BaseModel, Field

from Code.farbtyp import Augenfarbe, Haarfarbe, Schmuck, Unterton, analysiere_farbtyp

app = FastAPI(
    title="Farbtyp-Analyse – Style-Assistent",
    description="Bestimmt aus Haarfarbe, Augenfarbe, Hautunterton und Schmuckpräferenz "
                "den Farbtyp (Frühling/Sommer/Herbst/Winter) inkl. Farbpalette mit Farbcodes.",
    version="1.0.0",
)


class FarbtypAnfrage(BaseModel):
    haarfarbe: Haarfarbe = Field(..., description="Natürliche Haarfarbe")
    augenfarbe: Augenfarbe = Field(..., description="Augenfarbe")
    unterton: Unterton = Field(..., description="Hautunterton (Tipp: Adern am Handgelenk grünlich = warm, bläulich = kühl)")
    schmuck: Schmuck = Field(..., description="Welcher Schmuck steht dir besser?")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"haarfarbe": "dunkelbraun", "augenfarbe": "dunkelbraun",
                 "unterton": "warm", "schmuck": "Gold"}
            ]
        }
    }


class Farbe(BaseModel):
    name: str
    hex: str


class Begruendung(BaseModel):
    temperatur_score: int
    temperatur: str
    tiefe_score: int
    tiefe: str


class FarbtypAntwort(BaseModel):
    farbtyp: str
    beschreibung: str
    begruendung: Begruendung
    farbpalette: list[Farbe]
    zu_meidende_farben: list[Farbe]
    lippenstift_empfehlung: list[Farbe]
    schmuck_empfehlung: str


@app.get("/")
def root():
    return {"status": "ok", "info": "Farbtyp-Analyse API – Dokumentation unter /docs"}


@app.post("/farbtyp-analyse", response_model=FarbtypAntwort)
def farbtyp_analyse(anfrage: FarbtypAnfrage):
    return analysiere_farbtyp(
        haarfarbe=anfrage.haarfarbe,
        augenfarbe=anfrage.augenfarbe,
        unterton=anfrage.unterton,
        schmuck=anfrage.schmuck,
    )
