# Keycap-Studio (Blender)

Parametrische 3D-Szenen und Produktbilder der Keycap-Sets. Legenden kommen als Vektoren direkt aus dem Release-PDF, Affinity ist nicht nötig.
Getestet mit Blender 5.1.1, Cycles/OptiX. `prep.py` braucht PyMuPDF, Pillow, numpy und shapely.

| Schritt | Befehl |
|---|---|
| 1. Textur + Layout | `py -3 scripts/keycap_studio/prep.py [alpine\|hello]` |
| 2. Szene bauen | `blender -b --python build.py -- <alpine\|hello> <render-Ordner> <out.blend>` |
| 3. Rendern | `blender -b <out.blend> --python shot.py -- <set> <hero\|macro\|enter\|top\|cap\|cmp\|side> <day\|night> <out.png> [Skalierung] [Samples]` |
| Szene mit Licht speichern | wie 3, zusätzlich `<ziel.blend>` als letztes Argument |

Für Schritt 2 und 3 absolute Pfade verwenden. `render-Ordner` ist `templates/hersteller/<Set>/render`.
Eingabe sind dort `<set>_keys.json` (Tastenpositionen) und das Release-PDF; dessen Pfad steht in `prep.py` unter `CFG` und muss bei einem neuen Release angepasst werden.

## Video
`video.py` rendert vier Einstellungen als Einzelbilder und schneidet sie mit Überblendungen (325 Frames, 24 fps), wahlweise `16x9` (1920 x 1080) oder `9x16` (1080 x 1920, eigene Kamerawege). Aufruf steht im Kopf der Datei. Läuft für Alpine (Nacht-Szene, LEDs gehen auf) und Hello (Tag-Szene, ohne LEDs). Dauer rund 30 Minuten auf der RTX 4070 SUPER, abgebrochene Läufe sind fortsetzbar.

## Kappenmaße
Stehen in `build.py` (`P`, `ROWS`).
- **Alpine (STA)**: v4, Freigabe Anton 2026-12-23 (v3 mit durchhängender Seitenkante und Fühlstrichen auf F/J), aus Handyfotos des Prototyps gemessen (IMG_8343 Seite, IMG_8344 oben, IMG_8345 Fühlstrich J), Genauigkeit einige Zehntelmillimeter. Keine Werkzeugmaße.
- **Hello (MOA)**: Freigabe Anton 2026-10-05, bestätigt 2026-12-23.

Das Gehäuse ist neutral und kein echtes Produkt.
