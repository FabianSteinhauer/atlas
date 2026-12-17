# Graphische Züge – Atlas zu *Unter dem Gesetz*

Graph, Karte und Zeitleiste der Beiträge von [unterdemgesetz.de](https://unterdemgesetz.de/), erreichbar unter <https://atlas.unterdemgesetz.de/>.

- **Graph:** Beiträge und ihre Register, umschaltbar nach Personen, Orten und Sachregister.
- **Karte:** die Orte des Ortsregisters.
- **Zeitleiste:** alle Beiträge nach Datum und Sachregister.

## Daten

`data.json` wird jeden Morgen von der Action *Daten aktualisieren* aus der öffentlichen WordPress-API neu gebaut (`scripts/build.py`).
Personen- und Ortsregister sind Schlagwörter, das Sachregister sind Kategorien.
Ein neuer Ort wird erkannt, wenn in der Beschreibung seines Schlagworts in WordPress Koordinaten stehen, etwa `-8.05, -34.88` (Breite, Länge). Sonst erscheint er als Person. Die Orte von 2026 stehen zusätzlich in `orte.json`.

Kartengrundlage: Natural Earth über [world-atlas](https://github.com/topojson/world-atlas) (`welt.json`).
