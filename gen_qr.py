#!/usr/bin/env python3
"""QR-Codes je Raum für die Demo (segno). Ziel: GitHub-Pages-URL + ?room=<id>.

Erzeugt:
  qr/room-<id>.svg   — druckbar (Vektor)
  qr/room-<id>.png   — für Slides/Vault (600 px)
  qr/poster.html     — A5-Druckbogen mit allen QRs (Demo-Türanschriften)
"""
import pathlib, urllib.parse, segno

BASE_URL = "https://prodbymoon.github.io/raumschild-demo/?room="
OUT = pathlib.Path(__file__).parent / "qr"
OUT.mkdir(exist_ok=True)

ROOMS = [
    ("7.2.14",  "Raum 7.2.14 — Haus 7, Etage 2 (Demo)"),
    ("7.3.22",  "Raum 7.3.22 — Haus 7, Etage 3 (Demo)"),
    ("1.4.11",  "Raum 1.4.11 — Haus 1, Etage 4 / PC-Pool (Demo)"),
    ("AS.1.03", "Raum AS.1.03 — Haus AS, Etage 1 (Demo)"),
]

items = []
for rid, label in ROOMS:
    url = BASE_URL + urllib.parse.quote(rid, safe="")
    svg = segno.make(url, error="m")
    svg.save(str(OUT / f"room-{rid.replace('.', '_')}.svg"), scale=12, border=4, dark="#003B79")
    svg.save(str(OUT / f"room-{rid.replace('.', '_')}.png"), scale=12, border=4, dark="#003B79")
    items.append((url, str(OUT / f"room-{rid.replace('.','_')}.svg"), label))
    print(url)

rows = "\n".join(
    f'<div class="tile"><img src="{p.split("/")[-1]}" alt="{lbl}"><div class="lbl">{lbl.split(" — ")[0]}</div>'
    f'<div class="sub">{lbl.split(" — ")[1]}</div><div class="url">{u}</div></div>'
    for (u, p, lbl) in items)
poster = f"""<!doctype html><html lang="de"><head><meta charset="utf-8">
<title>Demo-Poster: QR je Raum</title><style>
 @page {{ size: A4; margin: 12mm; }}
 body {{ font-family: 'Liberation Sans', Arial, sans-serif; color: #003B79; }}
 h1 {{ font-size: 18px; margin: 0 0 4px; }}
 .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10mm; margin-top: 8mm; }}
 .tile {{ text-align: center; page-break-inside: avoid; }}
 img {{ width: 55mm; height: 55mm; }}
 .lbl {{ font-size: 16px; font-weight: bold; margin-top: 2mm; }}
 .sub {{ font-size: 12px; }}
 .url {{ font-size: 9px; color: #555; word-break: break-all; margin-top: 1mm; }}
 .demo {{ font-size: 11px; color: #444; margin-top: 4mm; }}
</style></head><body>
<h1>Digitales Raumschild — Demo (IndiProWo FH Erfurt)</h1>
<div class="demo">Mock-Daten · Zielarchitektur: QR &rarr; Wochenansicht ohne Anmeldung · gleiche Datenbasis wie künftiges E-Ink-Schild</div>
<div class="grid">{rows}</div>
</body></html>"""
(OUT / "poster.html").write_text(poster, encoding="utf-8")
print("poster:", OUT / "poster.html")
