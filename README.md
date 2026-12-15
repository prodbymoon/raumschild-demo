# Raumschild-Demo (FH Erfurt, IndiProWo 2026)

**Live:** https://prodbymoon.github.io/raumschild-demo/?room=7.2.14 — QR am Raum scannen → Wochenbelegung ohne Anmeldung, mobil-optimiert. Dieselbe Datenbasis rendert auch die Schild-Ansicht (E-Ink, 800×480).

**Status:** Demo mit klar gekennzeichneten Mock-Daten („Demo-Daten"-Markierung im UI). Sobald ein Maschinen-Feed aus Moses existiert (Umsetzungsplan: MathPlan-Export iCal/CSV je Raum), werden nur die JSON-Dateien unter `data/` gegen die Middleware getauscht — Frontend und Render-Pipeline bleiben identisch.

## Struktur
- `index.html` — mobile Web-App: Raumliste (ohne `?room=`), Wochenansicht (mit `?room=<id>`), „Heute"-Tab, laufende Veranstaltungen live markiert, **Datenschutz-Schalter** (Dozentennamen ein/ausblenden)
- `eink.html` — Schild-Ansicht im Browser (800×480, grayscale)
- `render_png.py` — serverseitiges PNG-Rendering der Schild-Ansicht aus demselben JSON (später die Middleware-Aufgabe, 1–4×/Tag pro Raum)
- `data/rooms.json` — Raumstamm (später: HIO FacilityService / conject FM)
- `data/room-<id>.json` — Wochenbelegung je Raum (später: Moses-Export)
- `qr/` — QR-Codes pro Raum (SVG druckbar, PNG für Slides) + `poster.html` (A4-Druckbogen)

## API-Vertrag (Feldset der Mock-Dateien)
`room-<id>.json`: `room, name, building, campus, capacity, features, week, demo, note, events[]`
`events[]`: `date (ISO), start, end, course, format, group, lecturer (optional → Privacy-Switch)`

Der Vertrag ist bewusst minimal gehalten: iCal vom Moses-Export → Parser → genau dieses JSON.

## Lokal laufen lassen
```bash
python3 -m http.server 8907
# → http://127.0.0.1:8907/?room=7.2.14
```

## Artefakte neu erzeugen
```bash
./.venv/bin/python generate_mock.py   # Mock-Wochenpläne schreiben
./.venv/bin/python gen_qr.py          # QR-Codes (URL-Konstante anpassen, falls URL ändert)
./.venv/bin/python render_png.py      # 800×480 Schild-PNGs (pillow)
```

## Deploy
Push nach `main` → GitHub Pages baut automatisch (Repo-Settings: Pages aus `/` auf `main`).
