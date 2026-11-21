"""
Business-Logik: Farbtyp-Analyse (Style-Assistent)

Regelbasiertes Modell nach der klassischen Vier-Jahreszeiten-Farbenlehre.
Zwei Achsen bestimmen den Farbtyp:
  1. Temperatur  (warm  <-> kühl)   -> aus Hautunterton, Schmuckpräferenz, Haarfarbe, Augenfarbe
  2. Tiefe       (hell  <-> dunkel) -> aus Haarfarbe und Augenfarbe

            |  hell        |  dunkel
    --------+--------------+-----------
    warm    |  Frühling    |  Herbst
    kühl    |  Sommer      |  Winter
"""

from enum import Enum


class Haarfarbe(str, Enum):
    hellblond = "hellblond"
    goldblond = "goldblond"
    aschblond = "aschblond"
    rot = "rot"
    hellbraun = "hellbraun"
    kastanienbraun = "kastanienbraun"
    dunkelbraun = "dunkelbraun"
    schwarz = "schwarz"
    grau = "grau"


class Augenfarbe(str, Enum):
    hellblau = "hellblau"
    blau = "blau"
    grau = "grau"
    gruen = "grün"
    haselnuss = "haselnuss"
    hellbraun = "hellbraun"
    dunkelbraun = "dunkelbraun"


class Unterton(str, Enum):
    warm = "warm"      # Adern eher grünlich, Haut golden/pfirsichfarben
    kuehl = "kühl"     # Adern eher bläulich, Haut rosig/bläulich
    neutral = "neutral"


class Schmuck(str, Enum):
    gold = "Gold"
    silber = "Silber"
    beides = "beides"


# Punkte je Merkmal: positive Temperatur = warm, negative = kühl
#                    positive Tiefe = dunkel, negative = hell
HAAR = {
    Haarfarbe.hellblond:      {"temperatur": 0,  "tiefe": -2},
    Haarfarbe.goldblond:      {"temperatur": 2,  "tiefe": -2},
    Haarfarbe.aschblond:      {"temperatur": -2, "tiefe": -1},
    Haarfarbe.rot:            {"temperatur": 2,  "tiefe": 1},
    Haarfarbe.hellbraun:      {"temperatur": 0,  "tiefe": -1},
    Haarfarbe.kastanienbraun: {"temperatur": 1,  "tiefe": 1},
    Haarfarbe.dunkelbraun:    {"temperatur": 0,  "tiefe": 2},
    Haarfarbe.schwarz:        {"temperatur": -1, "tiefe": 3},
    Haarfarbe.grau:           {"temperatur": -2, "tiefe": -1},
}

AUGEN = {
    Augenfarbe.hellblau:    {"temperatur": -1, "tiefe": -2},
    Augenfarbe.blau:        {"temperatur": -1, "tiefe": -1},
    Augenfarbe.grau:        {"temperatur": -1, "tiefe": -1},
    Augenfarbe.gruen:       {"temperatur": 1,  "tiefe": 0},
    Augenfarbe.haselnuss:   {"temperatur": 1,  "tiefe": 0},
    Augenfarbe.hellbraun:   {"temperatur": 1,  "tiefe": 1},
    Augenfarbe.dunkelbraun: {"temperatur": 0,  "tiefe": 2},
}

UNTERTON = {Unterton.warm: 3, Unterton.kuehl: -3, Unterton.neutral: 0}
SCHMUCK = {Schmuck.gold: 2, Schmuck.silber: -2, Schmuck.beides: 0}


FARBTYPEN = {
    "Frühling": {
        "beschreibung": "Warm und hell: klare, leuchtende Farben mit gelblicher Basis wirken frisch und strahlend.",
        "palette": [
            {"name": "Koralle", "hex": "#FF7F50"},
            {"name": "Pfirsich", "hex": "#FFCBA4"},
            {"name": "Warmes Gelb", "hex": "#FFD34E"},
            {"name": "Apfelgrün", "hex": "#8DB600"},
            {"name": "Türkis", "hex": "#40E0D0"},
            {"name": "Camel", "hex": "#C19A6B"},
            {"name": "Elfenbein", "hex": "#FFFFF0"},
            {"name": "Lachs", "hex": "#FA8072"},
        ],
        "zu_meiden": [
            {"name": "Schwarz", "hex": "#000000"},
            {"name": "Reinweiss", "hex": "#FFFFFF"},
            {"name": "Bordeaux", "hex": "#5E1224"},
            {"name": "Kühles Grau", "hex": "#8C92AC"},
        ],
        "lippenstift": [
            {"name": "Korallrot", "hex": "#F2545B"},
            {"name": "Pfirsich-Nude", "hex": "#E8A18A"},
            {"name": "Warmes Rosé", "hex": "#E07A7A"},
        ],
        "schmuck": "Gelbgold, Roségold, Messing; helle, glänzende Oberflächen",
    },
    "Sommer": {
        "beschreibung": "Kühl und hell: gedämpfte, pudrige Farben mit bläulicher Basis wirken harmonisch und elegant.",
        "palette": [
            {"name": "Puderrosa", "hex": "#E8B4C3"},
            {"name": "Lavendel", "hex": "#B57EDC"},
            {"name": "Taubenblau", "hex": "#7C98AB"},
            {"name": "Salbeigrün", "hex": "#9CAF88"},
            {"name": "Himbeere", "hex": "#C72C6A"},
            {"name": "Rauchgrau", "hex": "#A9A9B3"},
            {"name": "Altrosa", "hex": "#C08081"},
            {"name": "Marineblau soft", "hex": "#4A5D7E"},
        ],
        "zu_meiden": [
            {"name": "Orange", "hex": "#FF8C00"},
            {"name": "Senfgelb", "hex": "#E1AD01"},
            {"name": "Rostbraun", "hex": "#B7410E"},
            {"name": "Neongrün", "hex": "#39FF14"},
        ],
        "lippenstift": [
            {"name": "Rosenholz", "hex": "#B5656B"},
            {"name": "Beerenrosa", "hex": "#C25A7C"},
            {"name": "Kühles Nude", "hex": "#C9A0A0"},
        ],
        "schmuck": "Silber, Weissgold, Platin, Perlen; matte oder zarte Oberflächen",
    },
    "Herbst": {
        "beschreibung": "Warm und dunkel: satte, erdige Farben mit goldener Basis unterstreichen die natürliche Wärme.",
        "palette": [
            {"name": "Olivgrün", "hex": "#708238"},
            {"name": "Senfgelb", "hex": "#E1AD01"},
            {"name": "Rostrot", "hex": "#B7410E"},
            {"name": "Terrakotta", "hex": "#E2725B"},
            {"name": "Schokobraun", "hex": "#5C4033"},
            {"name": "Petrol", "hex": "#005F6A"},
            {"name": "Kürbis", "hex": "#D2691E"},
            {"name": "Creme", "hex": "#F5E6C8"},
        ],
        "zu_meiden": [
            {"name": "Pastellrosa", "hex": "#FFD1DC"},
            {"name": "Eisblau", "hex": "#A5F2F3"},
            {"name": "Reinweiss", "hex": "#FFFFFF"},
            {"name": "Pink", "hex": "#FF1493"},
        ],
        "lippenstift": [
            {"name": "Ziegelrot", "hex": "#A9442F"},
            {"name": "Terrakotta-Nude", "hex": "#B5654D"},
            {"name": "Warmes Braun", "hex": "#8B4C39"},
        ],
        "schmuck": "Gelbgold, Bronze, Kupfer; Holz- und Bernsteinelemente",
    },
    "Winter": {
        "beschreibung": "Kühl und dunkel: klare, kontrastreiche und intensive Farben mit bläulicher Basis wirken ausdrucksstark.",
        "palette": [
            {"name": "Schwarz", "hex": "#000000"},
            {"name": "Reinweiss", "hex": "#FFFFFF"},
            {"name": "Royalblau", "hex": "#4169E1"},
            {"name": "Smaragdgrün", "hex": "#009B77"},
            {"name": "Fuchsia", "hex": "#C71585"},
            {"name": "Kirschrot", "hex": "#B3001B"},
            {"name": "Eisgrau", "hex": "#D6DCE4"},
            {"name": "Aubergine", "hex": "#472C4C"},
        ],
        "zu_meiden": [
            {"name": "Beige", "hex": "#E8D8B5"},
            {"name": "Orange", "hex": "#FF8C00"},
            {"name": "Camel", "hex": "#C19A6B"},
            {"name": "Olivgrün", "hex": "#708238"},
        ],
        "lippenstift": [
            {"name": "Klassisches Blaurot", "hex": "#C8102E"},
            {"name": "Beere", "hex": "#8E3557"},
            {"name": "Fuchsia", "hex": "#C71585"},
        ],
        "schmuck": "Silber, Weissgold, Platin; klare, glänzende Steine",
    },
}


def analysiere_farbtyp(haarfarbe: Haarfarbe, augenfarbe: Augenfarbe,
                       unterton: Unterton, schmuck: Schmuck) -> dict:
    """Berechnet Temperatur- und Tiefen-Score und leitet daraus den Farbtyp ab."""
    temperatur = (UNTERTON[unterton] + SCHMUCK[schmuck]
                  + HAAR[haarfarbe]["temperatur"] + AUGEN[augenfarbe]["temperatur"])
    tiefe = HAAR[haarfarbe]["tiefe"] + AUGEN[augenfarbe]["tiefe"]

    # Bei Gleichstand (Score 0) entscheidet der Unterton bzw. die Haarfarbe
    if temperatur == 0:
        ist_warm = HAAR[haarfarbe]["temperatur"] >= 0
    else:
        ist_warm = temperatur > 0
    ist_dunkel = tiefe > 0

    if ist_warm:
        farbtyp = "Herbst" if ist_dunkel else "Frühling"
    else:
        farbtyp = "Winter" if ist_dunkel else "Sommer"

    daten = FARBTYPEN[farbtyp]
    return {
        "farbtyp": farbtyp,
        "beschreibung": daten["beschreibung"],
        "begruendung": {
            "temperatur_score": temperatur,
            "temperatur": "warm" if ist_warm else "kühl",
            "tiefe_score": tiefe,
            "tiefe": "dunkel" if ist_dunkel else "hell",
        },
        "farbpalette": daten["palette"],
        "zu_meidende_farben": daten["zu_meiden"],
        "lippenstift_empfehlung": daten["lippenstift"],
        "schmuck_empfehlung": daten["schmuck"],
    }
