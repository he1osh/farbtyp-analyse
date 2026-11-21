# Azure ML – Verkaufsprognose Online-Modeshop

**Ziel:** Mit Automated ML die täglich verkauften Artikel eines Online-Modeshops für die nächsten 7 Tage vorhersagen.

## Datensatz `modeshop_verkaeufe.csv`

Tägliche Daten vom 01.01.2023 bis 31.12.2025 (1096 Zeilen). Simulierter Datensatz (mit Claude erstellt, im Hilfsmittelverzeichnis deklarieren).

| Spalte | Rolle | Bedeutung |
|---|---|---|
| `datum` | **Zeitspalte** | Tag (JJJJ-MM-TT) |
| `verkaufte_artikel` | **Zielvariable** | Anzahl verkaufte Kleidungsstücke pro Tag |
| `temperatur_c` | Feature | Tagesmitteltemperatur Basel |
| `niederschlag_mm` | Feature | Regen (bei Regen wird mehr online bestellt) |
| `wochenende` | Feature | 1 = Samstag/Sonntag |
| `rabattaktion` | Feature | 1 = Sale, Black Friday oder Aktion |
| `feiertag` | Feature | 1 = Feiertag Basel-Stadt |

Eingebaute Muster: Wachstumstrend, Saison (Dezember-Hoch), Wochenende +, Rabattaktion ca. +45 Artikel.

`test_naechste_7_tage.csv` enthält die 7 Tage nach Trainingsende (01.–07.01.2026) **ohne** Zielwert – diese werden im Notebook an den Endpoint geschickt.

## Vorbereitung (jedes Mal)
1. Cisco VPN verbinden
2. https://aka.ms/PIM → beide Rollen aktivieren → E-Mail abwarten
3. Abmelden, Browser schliessen, neu anmelden auf https://ml.azure.com

## Schritte in Azure ML Studio

1. **Workspace erstellen:** Name z. B. `aiops-helin-koyuncu`, persönliche Ressourcengruppe `y-rgr-aiops-helin-koyuncu` wählen
2. **Automatisiertes ML → + Neuer automatisierter ML-Auftrag**
   - Experiment: `modeshop-verkaeufe` · Auftrag: `modeshop-prognose-7-tage`
3. **Aufgabentyp:** *Zeitreihenvorhersage*
4. **Daten:** *Erstellen* → Tabellarisch → aus lokalen Dateien → `modeshop_verkaeufe.csv` hochladen
   - Schema prüfen: `datum` = Datum, übrige = Zahl (Ganzzahl/Dezimal)
5. **Aufgabeneinstellungen:**
   - Zielspalte: `verkaufte_artikel`
   - Zeitspalte: `datum`
   - Zeitreihenbezeichner: *keine* (nur ein Shop)
   - Prognosehorizont: `7`
   - Primäre Metrik: *Normalisierte mittlere quadratische Abweichung (NRMSE)* (Standard)
   - **Limits (Kosten!):** Experiment-Timeout `60` Minuten, max. Versuche `20`
   - Validierung: *Kreuzvalidierung*, Anzahl `5` (oder Automatisch)
6. **Compute:** Computecluster, CPU, kleine VM (z. B. `Standard_DS3_v2`), **Min. Knoten 0**, Max. Knoten 1–2, Leerlauf bis Herunterskalieren 120 s
7. **Training starten** – dauert ca. 30–60 Min. Danach: Auftrag öffnen → *Modelle + untergeordnete Aufträge* → bestes Modell → *Metriken* (Screenshot für die Arbeit!)
8. **Bereitstellen:** bestes Modell → *Bereitstellen* → *Echtzeitendpunkt* → kleinste VM, Instanzanzahl 1 → ca. 10 Min. warten bis *Erfolgreich*
9. **Endpunkt → Nutzen (Consume):** REST-URL und Primärschlüssel kopieren
10. **Notebook `endpoint_test.ipynb`** (in Azure ML *Notebooks* hochladen zusammen mit `test_naechste_7_tage.csv`, oder lokal in VS Code): URL + Key einsetzen, alle Zellen ausführen
    - Falls Fehler 400: im Tab *Nutzen* das Beispiel-JSON ansehen und den Payload anpassen bzw. die Notebook-Vorlage von Moodle verwenden
11. **Screenvideo:** Endpunkt (Status, REST-URL) → Notebook-Aufruf → Ergebnis (Tabelle + Grafik)

## Danach sofort aufräumen (Kosten!)
- portal.azure.com → Ressourcengruppen → `y-rgr-aiops-helin-koyuncu` → **Kostenverwaltung → Kostenanalyse** (Screenshot für Kapitel 3.1!)
- Endpunkt löschen, dann alle Ressourcen in der Ressourcengruppe entfernen
- Erwartete Kosten: unter CHF 10.–
