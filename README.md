# Atlas zu *Unter dem Gesetz*

Graph, Karte und Zeitleiste der Beiträge von [unterdemgesetz.de](https://unterdemgesetz.de/), erreichbar unter <https://atlas.unterdemgesetz.de/>.

- **Graph:** Beiträge und ihre Register, umschaltbar nach Personen, Orten und Sachregister.
- **Karte:** die Orte des Ortsregisters.
- **Zeitleiste:** alle Beiträge nach Datum und Sachregister.

## Daten

`data.json` wird jeden Morgen von der Action *Daten aktualisieren* aus der öffentlichen WordPress-API neu gebaut (`scripts/build.py`).
Personen- und Ortsregister sind Schlagwörter, das Sachregister sind Kategorien.
Ein neuer Ort braucht einen Eintrag mit Koordinaten in `orte.json`, sonst erscheint er als Person.

Kartengrundlage: Natural Earth über [world-atlas](https://github.com/topojson/world-atlas) (`welt.json`).
