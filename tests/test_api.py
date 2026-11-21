from fastapi.testclient import TestClient

from Code.main import app

client = TestClient(app)


def anfrage(haar, augen, unterton, schmuck):
    r = client.post("/farbtyp-analyse", json={
        "haarfarbe": haar, "augenfarbe": augen, "unterton": unterton, "schmuck": schmuck})
    assert r.status_code == 200
    return r.json()


def test_fruehling():
    assert anfrage("goldblond", "blau", "warm", "Gold")["farbtyp"] == "Frühling"


def test_sommer():
    assert anfrage("aschblond", "grau", "kühl", "Silber")["farbtyp"] == "Sommer"


def test_herbst():
    assert anfrage("rot", "grün", "warm", "Gold")["farbtyp"] == "Herbst"


def test_winter():
    assert anfrage("schwarz", "dunkelbraun", "kühl", "Silber")["farbtyp"] == "Winter"


def test_antwort_enthaelt_farbcodes():
    daten = anfrage("dunkelbraun", "dunkelbraun", "warm", "Gold")
    assert all(f["hex"].startswith("#") for f in daten["farbpalette"])
    assert daten["zu_meidende_farben"] and daten["lippenstift_empfehlung"]


def test_ungueltige_eingabe():
    r = client.post("/farbtyp-analyse", json={
        "haarfarbe": "lila", "augenfarbe": "blau", "unterton": "warm", "schmuck": "Gold"})
    assert r.status_code == 422
