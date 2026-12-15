#!/usr/bin/env python3
"""Mock-Daten für die Raumschild-Demo (FH Erfurt, IndiProWo).

Erzeugt die exakten Dateien, die später die Middleware aus dem Moses-Feed baut:
  data/rooms.json        — Raumstamm (später: HIO FacilityService / conject FM)
  data/room-<id>.json    — Wochenbelegung je Raum (später: Moses-Export iCal/CSV)

Demo-Markierung bleibt drin, bis ein echter Feed angeschlossen ist.
"""
import json, datetime, pathlib

BASE = pathlib.Path(__file__).parent / "data"
BASE.mkdir(exist_ok=True)

# KW 51: Montag 14.12. – Freitag 18.12.2026
WEEK = {day: datetime.date(2026, 12, 14 + i).isoformat() for i, day in enumerate(["monday","tuesday","wednesday","thursday","friday"])}
WEEK_LABEL = "KW 51 · 14.–18.12.2026"

ROOMS = [
    {"id": "7.2.14", "name": "Raum 7.2.14", "building": "Haus 7", "campus": "Altonaer Str.", "capacity": 32,
     "features": ["Beamer", "Whiteboard"]},
    {"id": "7.3.22", "name": "Raum 7.3.22", "building": "Haus 7", "campus": "Altonaer Str.", "capacity": 45,
     "features": ["Beamer"]},
    {"id": "1.4.11", "name": "Raum 1.4.11", "building": "Haus 1", "campus": "Altonaer Str.", "capacity": 18,
     "features": ["PC-Pool"]},
    {"id": "AS.1.03", "name": "Raum AS.1.03", "building": "Haus AS", "campus": "Leipziger Str. (Altstadt)", "capacity": 60,
     "features": ["Beamer", "Mikrofonanlage"]},
]

# Dochtüren-Pläne: pro Raum Wochenvorlage (day -> [(start,end,course,format,group,lecturer)])
PLANS = {
    "7.2.14": {
        "monday": [
            ("08:00","09:30","Mathematik I","Vorlesung","WIN 1A","Prof. Muster"),
            ("10:00","11:30","Programmieren (Python)","Übung","WIN 1B","Dr. Beispiel"),
            ("14:00","15:30","Webtechnologien","Vorlesung","AI 3A","Prof. Muster"),
        ],
        "tuesday": [
            ("08:00","09:30","Mathematik I","Übung","WIN 1B","Dr. Beispiel"),
            ("10:00","11:30","Software-Engineering","Vorlesung","AI 1A","Prof. Beispielin"),
            ("14:00","15:30","IndiProWo-Raumschild","Projektmeeting","Team 10","Projektteam"),
        ],
        "wednesday": [
            ("10:00","11:30","Programmieren (Python)","Vorlesung","WIN 1A","Dr. Beispiel"),
            ("12:00","13:30","Webtechnologien","Übung","AI 3B","Prof. Muster"),
        ],
        "thursday": [
            ("08:00","09:30","Mathematik I","Vorlesung","WIN 1A","Prof. Muster"),
            ("10:00","11:30","Datenschutz & IT-Recht","Vorlesung","WIN 2A","Prof. Demo"),
            ("14:00","15:30","Software-Engineering","Tutorium","AI 1B","Dr. Beispiel"),
            ("16:00","17:30","Webtechnologien","Vorlesung","AI 3A","Prof. Muster"),
        ],
        "friday": [
            ("08:00","09:30","IndiProWo-Raumschild","Projektworkshop","Team 10","Projektteam"),
            ("10:00","11:30","Software-Engineering","Vorlesung","AI 1A","Prof. Beispielin"),
        ],
    },
    "7.3.22": {
        "monday": [
            ("10:00","11:30","Bauphysik","Vorlesung","GB 2A","Prof. Plangip"),
            ("14:00","15:30","Baukonstruktion","Übung","GB 1A","Dr. Entwurf"),
        ],
        "tuesday": [
            ("08:00","09:30","Bauphysik","Übung","GB 2B","Prof. Plangip"),
            ("12:00","13:30","Stadtplanung","Vorlesung","AR 3A","Prof. Kritzelei"),
        ],
        "wednesday": [
            ("08:00","09:30","Baukonstruktion","Vorlesung","GB 1A","Dr. Entwurf"),
            ("10:00","11:30","Bauphysik","Labor","GB 2A","Prof. Plangip"),
            ("14:00","15:30","Architekturgeschichte","Vorlesung","AR 1A","Prof. Kritzelei"),
        ],
        "thursday": [],
        "friday": [
            ("10:00","11:30","IndiProWo-Raumschild","Projektmeeting","Team 10","Projektteam"),
        ],
    },
    "1.4.11": {
        "monday": [
            ("08:00","09:30","Digitale Signalverarbeitung","Labor","AI 2A","Dr. Welle"),
            ("10:00","11:30","Rechnerarchitektur","Übung","AI 1A","Prof. Baustein"),
        ],
        "tuesday": [
            ("10:00","11:30","Digitale Signalverarbeitung","Vorlesung","AI 2B","Dr. Welle"),
            ("14:00","15:30","Rechnerarchitektur","Vorlesung","AI 1A","Prof. Baustein"),
        ],
        "wednesday": [
            ("08:00","09:30","Rechnerarchitektur","Labor","AI 1B","Prof. Baustein"),
            ("12:00","13:30","IndiProWo-Raumschild","Projektmeeting","Team 10","Projektteam"),
        ],
        "thursday": [
            ("14:00","15:30","Digitale Signalverarbeitung","Übung","AI 2A","Dr. Welle"),
            ("16:00","17:30","Klausur: Rechnerarchitektur","Klausur","AI 1A","Prof. Baustein"),
        ],
        "friday": [],
    },
    "AS.1.03": {
        "monday": [
            ("08:00","09:30","Soziale Arbeit I","Vorlesung","SA 1A","Prof. Praxis"),
            ("10:00","11:30","Bildung und Erziehung","Vorlesung","BE 1A","Dr. Krippenfeder"),
            ("14:00","15:30","Medienpädagogik","Übung","SA 2A","Prof. Praxis"),
        ],
        "tuesday": [
            ("08:00","09:30","Bildung und Erziehung","Übung","BE 1B","Dr. Krippenfeder"),
            ("10:00","11:30","Soziale Arbeit I","Tutorium","SA 1B","Prof. Praxis"),
        ],
        "wednesday": [
            ("10:00","11:30","Medienpädagogik","Vorlesung","SA 2A","Prof. Praxis"),
        ],
        "thursday": [
            ("08:00","09:30","Soziale Arbeit I","Vorlesung","SA 1A","Prof. Praxis"),
            ("12:00","13:30","Medienpädagogik","Projektarbeit","SA 2B","Prof. Praxis"),
        ],
        "friday": [
            ("14:00","15:30","IndiProWo-Raumschild","Projektmeeting","Team 10","Projektteam"),
        ],
    },
}

DEMO_NOTE = "Demo-/Mock-Daten: keine echten Stundenplan-Daten. Zielarchitektur: derselbe Endpunkt liefert später echte Wochenbelegung aus Moses."

rooms_doc = {"week": WEEK_LABEL, "demo": True, "note": DEMO_NOTE, "rooms": ROOMS}
(BASE / "rooms.json").write_text(json.dumps(rooms_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

for r in ROOMS:
    events = []
    for day, evs in PLANS[r["id"]].items():
        d = WEEK[day]
        for (s, e, course, form, grp, doz) in evs:
            events.append({"date": d, "start": s, "end": e, "course": course, "format": form,
                           "group": grp, "lecturer": doz})
    events.sort(key=lambda x: (x["date"], x["start"]))
    doc = {"room": r["id"], "name": r["name"], "building": r["building"], "campus": r["campus"],
           "capacity": r["capacity"], "features": r["features"], "week": WEEK_LABEL, "demo": True,
           "note": DEMO_NOTE, "events": events}
    (BASE / f"room-{r['id'].replace('.', '_')}.json").write_text(
        json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

print("geschrieben:", sorted(p.name for p in BASE.iterdir()))
