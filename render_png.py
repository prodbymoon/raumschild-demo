#!/usr/bin/env python3
"""Rendert die Schild-Ansicht serverseitig als 800x480-PNG (grayscale).

Produkt-faithful: später rendert genau dieses Skript (in der Middleware) aus
dem realen Moses-Feed die PNGs für die E-Ink-Schilder. Eingang hier: Mock-JSON
aus generate_mock.py — identisches Feldset wie der echte Feed.

Output: eink/room-<id>_800x480.png
"""
import json, pathlib, datetime
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit("PIL fehlt — im venv ausführen: ./.venv/bin/python render_png.py (venv braucht pillow)")

W, H = 800, 480
OUT = pathlib.Path(__file__).parent / "eink"
OUT.mkdir(exist_ok=True)
DATA = pathlib.Path(__file__).parent / "data"

FD = "/usr/share/fonts/truetype/dejavu/"
f_room  = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 46)
f_sub   = ImageFont.truetype(FD + "DejaVuSans.ttf", 17)
f_week  = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 20)
f_stamp = ImageFont.truetype(FD + "DejaVuSans.ttf", 14)
f_day   = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 16)
f_ddate = ImageFont.truetype(FD + "DejaVuSans.ttf", 12)
f_time  = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 14)
f_crs   = ImageFont.truetype(FD + "DejaVuSans.ttf", 14)
f_meta  = ImageFont.truetype(FD + "DejaVuSans.ttf", 11)
f_dash  = ImageFont.truetype(FD + "DejaVuSans.ttf", 14)
f_foot  = ImageFont.truetype(FD + "DejaVuSans.ttf", 13)

BLACK, GRAY_D, GRAY_M, GRAY_L, WHITE = 0, 110, 170, 210, 255
short = ["Mo", "Di", "Mi", "Do", "Fr"]
full  = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag"]

def el(draw, xy, text, font, fill=BLACK, max_w=None, suffix="…"):
    """Text, hart gekürzt auf max_w (Pufferbreite)."""
    if max_w is not None and draw.textlength(text, font=font) > max_w:
        while text and draw.textlength(text + suffix, font=font) > max_w:
            text = text[: -1]
        text = text + suffix
    draw.text(xy, text, font=font, fill=fill)

def fit(draw, xy, text, font_path, sizes, fill=BLACK, max_w=None):
    """Schriftgrößen-Stepdown statt Sofort-Ellipsis; ellipsis nur als letzter Fallback."""
    if max_w is None:
        draw.text(xy, text, font=ImageFont.truetype(font_path, sizes[0]), fill=fill)
        return
    for s in sizes:
        f = ImageFont.truetype(font_path, s)
        if draw.textlength(text, font=f) <= max_w:
            draw.text(xy, text, font=f, fill=fill)
            return
    fs = ImageFont.truetype(font_path, sizes[-1])
    while text and draw.textlength(text + "…", font=fs) > max_w:
        text = text[:-1]
    draw.text(xy, text + "…", font=fs, fill=fill)

def render(room_doc):
    img = Image.new("L", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    f_crs12 = ImageFont.truetype(FD + "DejaVuSans.ttf", 12)
    f_day16b = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 16)
    f_day14b = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 14)

    # Kopf
    el(d, (18, 10), room_doc["room"], f_room)
    el(d, (18, 64), f'{room_doc["building"]} · {room_doc["campus"]}', f_sub, fill=GRAY_D, max_w=300)
    week = room_doc["week"]
    now = datetime.datetime.now()
    stamp = f"Stand {now.strftime('%d.%m.')}, {now.strftime('%H:%M')} Uhr"
    d.text((W - 18 - d.textlength(week, font=f_week), 14), week, font=f_week, fill=BLACK)
    d.text((W - 18 - d.textlength(stamp, font=f_stamp), 66), stamp, font=f_stamp, fill=GRAY_D)
    d.line([(0, 92), (W, 92)], fill=BLACK, width=3)

    # 5 Tagesspalten
    by_day = {}
    for e in room_doc["events"]:
        by_day.setdefault(e["date"], []).append(e)
    dates = sorted(by_day.keys())
    today_iso = datetime.date.today().isoformat()
    col_w = W / 5.0
    top, col_h = 96, 336
    for i, iso in enumerate(dates):
        x0 = i * col_w
        today = iso == today_iso
        if today:
            d.rectangle([x0, top, x0 + col_w, top + col_h], fill=GRAY_L)
        # Tageskopf: Kurzform + Datum (kein Stutzen des Wochentags)
        d.text((x0 + 10, top + 6), short[i], font=f_day16b, fill=BLACK)
        wdt = d.textlength(iso[8:] + ".12", font=f_ddate)
        d.text((x0 + col_w - 10 - wdt, top + 9), iso[8:] + ".12", font=f_ddate, fill=GRAY_D)
        evs = by_day[iso]
        y = top + 30
        if not evs:
            d.text((x0 + 10, y + 6), "— keine Termine", font=f_dash, fill=GRAY_M)
            continue
        for e in evs:
            if y > top + col_h - 40:
                el(d, (x0 + 10, y), "…", f_dash, fill=GRAY_D)
                break
            t = f'{e["start"]}–{e["end"]}'
            d.text((x0 + 10, y), t, font=f_time, fill=GRAY_D)
            y += 17
            fit(d, (x0 + 10, y), e["course"], FD + "DejaVuSans.ttf", [14, 12, 11], max_w=col_w - 24)
            y += 17
            m = " · ".join(x for x in [e.get("group"), e.get("lecturer")] if x)
            fit(d, (x0 + 10, y), m, FD + "DejaVuSans.ttf", [11, 10], fill=GRAY_D, max_w=col_w - 24)
            y += 21
        d.line([(x0 + col_w, top), (x0 + col_w, top + col_h)], fill=GRAY_L, width=1)

    # Fuß
    d.rectangle([0, H - 34, W, H], fill=BLACK)
    d.text((18, H - 26), "FH Erfurt · Digitaler Türplan (Demo / Mock-Daten)", font=f_foot, fill=WHITE)
    qr = "Wochenansicht mobil: QR am Türrahmen"
    d.text((W - 18 - d.textlength(qr, font=f_foot), H - 26), qr, font=f_foot, fill=WHITE)

    out = OUT / f"room-{room_doc['room'].replace('.', '_')}_800x480.png"
    img.save(out)
    return out

if __name__ == "__main__":
    paths = []
    for p in sorted(DATA.glob("room-*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        paths.append(render(doc))
    print("\n".join(str(x) for x in paths))
