#!/usr/bin/env python3
"""Draws the animated SVGs used by README.md.

Each drawing has a wide and a narrow layout, in a dark and a light version:
assets/profile/{harbour,voyage,pipeline,yard}-{wide,narrow}-{dark,light}.svg

Run: pip install fonttools uharfbuzz && python scripts/build_profile.py
"""

import json
import math
from pathlib import Path

from draw import Motion, circle, g, move, n, path, rect, svg, text, width

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "assets" / "profile"

THEMES = {
    "dark": dict(
        sky="#12283A", glow="#2A4A5C", hill="#1C3A4B", far="#26495C", sea="#0E3B4A", sea2="#0A2E3B",
        foam="#3E7C8C", ink="#F4EFE3", soft="#B9CBD3", accent="#F2B04C", quay="#51616B", quay2="#3B4952",
        land="#24424F", coast="#3D6272", chart="#12283A", sun="#F4EFE3", lamp="#FFD88A",
        page="#F0F6FC", page2="#9DA7B3", rule="#3D444D", node="#0D1117", run="#56B6C9", ok="#4CB782", bad="#E5664F"),
    "light": dict(
        sky="#CFE4E6", glow="#F4E6CC", hill="#9CC0C4", far="#B4D0D1", sea="#2F8492", sea2="#236B79",
        foam="#8CC6CD", ink="#12303B", soft="#34535E", accent="#9A3A1E", quay="#93A1A5", quay2="#74848A",
        land="#F2E6CF", coast="#C9B78F", chart="#CFE4E6", sun="#F3B54A", lamp="#FFF4D2",
        page="#1F2328", page2="#59636E", rule="#C9D1D9", node="#FFFFFF", run="#1F7A8C", ok="#1F7F55", bad="#BF3B23"),
}
BOX = {"red": "#BE4630", "ochre": "#D9982F", "blue": "#3F7FA3", "green": "#3C8A68",
       "cream": "#E0D2B2", "slate": "#566B78"}
CRANE, CRANE2 = "#E39A2D", "#B87718"


def container(x, y, w, h, color, label="", size=13.0):
    """A side-on shipping container with corrugation and a painted label."""
    fill = BOX[color]
    dark = color in ("cream", "ochre")
    ribs = "".join(f"M{n(float(x + i))} {n(float(y + 3))}v{n(float(h - 6))}" for i in range(5, int(w) - 2, 5))
    out = [rect(x, y, w, h, fill, 1.5), path(ribs, stroke="#000", sw=1, extra='opacity=".13"'),
           path(f"M{n(float(x))} {n(float(y + 1))}h{w}", stroke="#fff", sw=2, extra='opacity=".22"'),
           path(f"M{n(float(x))} {n(float(y + h - 1))}h{w}", stroke="#000", sw=2, extra='opacity=".22"')]
    if label:
        lw = width(label, size, "label") + 8
        out += [rect(x + (w - lw) / 2, y + 4, lw, h - 8, fill),
                text(x + w / 2, y + h / 2 + size * .35, label, size, "#1B2A31" if dark else "#FFFFFF",
                     "label", "middle")]
    return "".join(out)


# ---------------------------------------------------------------- hero

CW, CH = 64, 26
SLOTS = (162, 229, 296)
CARGO = (("Linta AI", "red"), ("ArkelOps", "green"), ("CityPortal", "ochre"))
BASE = (("Redis", "slate"), ("Postgres", "blue"), ("Kafka", "cream"))
PICK, DECK, BEAM, QUAY = -38, -30, -158, -16


def harbour_scene(t, m, left, right):
    """Crane loads three containers, the ship leaves, comes back empty and docks again.
    Local origin: sea level at y=0, quay edge at x=-60. `left`/`right` bound the sea."""
    total, step = 24, 4.5
    away, back = right - 60, left - 440
    ship = m.track(total, [(0, move()), (14, move()), (18, move(away)), (18.01, move(back)), (23, move()), (24, move())])

    trolley, hoist, cargo, stack = [(0, move(PICK))], [(0, move(0, 0))], [], []
    lift = 6
    for i, (label, color) in enumerate(CARGO):
        s, sx, sy = i * step, SLOTS[i], DECK - 2 * CH
        py = QUAY - CH * (3 - i)
        drop_pick, drop_ship = py - BEAM - 20 - lift, sy - BEAM - 20 - lift
        trolley += [(s + 1.5, move(PICK)), (s + 2.6, move(sx)), (s + 3.6, move(sx)), (s + step, move(PICK))]
        hoist += [(s + .7, move(0, drop_pick)), (s + .8, move(0, drop_pick)), (s + 1.5, move()), (s + 2.6, move()),
                  (s + 3.3, move(0, drop_ship)), (s + 3.4, move(0, drop_ship)), (s + 3.9, move())]
        top = BEAM + 20 + lift
        a, b, c = move(PICK - sx, py - sy), move(PICK - sx, top - sy), move(0, top - sy)
        pos = m.track(total, [(0, a), (s + .8, a), (s + 1.5, b), (s + 2.6, c), (s + 3.3, move()), (24, move())])
        seen = m.track(total, [(0, "0"), (s + .74, "0"), (s + .75, "1"), (18, "1"), (18.01, "0"), (24, "0")], "opacity", "linear")
        cargo.append(g(g(container(sx, sy, CW, CH, color, label), pos), seen))
        wait = m.track(total, [(0, "1"), (s + .74, "1"), (s + .75, "0"), (20 - i * .5, "0"), (20.6 - i * .5, "1"), (24, "1")],
                       "opacity", "linear")
        stack.append(g(container(PICK, py, CW, CH, color, label), wait, 'opacity="0"'))
    trolley.append((24, move(PICK)))
    hoist.append((24, move()))

    end = right + 10
    quay = (rect(-60, QUAY, end + 60, 60, t["quay"]) + rect(-60, QUAY, end + 60, 4, t["quay2"])
            + "".join(rect(x, QUAY + 10, 5, 22, t["quay2"], 2) for x in range(-50, int(end), 34)))

    legs = ""
    for x in (40, 372):
        legs += path(f"M{x} {QUAY}V{BEAM}M{x+18} {QUAY}V{BEAM}", stroke=CRANE2, sw=5)
        legs += path(f"M{x} {QUAY-8}L{x+18} {QUAY-52}L{x} {QUAY-96}L{x+18} {BEAM}", stroke=CRANE2, sw=2)
        legs += rect(x - 6, QUAY - 6, 30, 6, t["quay2"], 2)
    beam = (rect(-46, BEAM, 444, 9, CRANE, 1)
            + path("M49 -190L-40 -156M49 -190L210 -156M381 -190L210 -156M381 -190L394 -156", stroke=CRANE2, sw=2)
            + rect(45, -192, 8, 36, CRANE) + rect(377, -192, 8, 36, CRANE)
            + circle(49, -195, 2.5, t["bad"]) + circle(381, -195, 2.5, t["bad"]))
    tr, ho = m.track(total, trolley), m.track(total, hoist)
    spreader = (path("M10 -260V6M54 -260V6", stroke=t["ink"], sw=1.2, extra='opacity=".75"')
                + rect(4, 0, 56, 5, CRANE, 1) + rect(2, 3, 5, 3, CRANE2) + rect(57, 3, 5, 3, CRANE2))
    hanging = g(g(g(spreader, ho), extra=f'transform="translate(0,{BEAM + 20})"'), extra='clip-path="url(#below)"')
    lifting = g(g(rect(8, BEAM + 7, 48, 7, CRANE2, 2) + hanging, tr))

    hull = path(f"M96 {DECK-6}H152V{DECK}H364L372 {DECK-12}H412Q404 2 392 22H104Q97 4 96 {DECK-6}Z", BOX["red"])
    hull += path("M98.500 4H401Q397 14 392 22H104Q100 14 98.500 4Z", "#7E2C1D")
    hull += text(300, -6, "PRODUCTION", 15, "#FFFFFF", "label", "middle", 1.5)
    window = t["lamp"] if t["ink"] == "#F4EFE3" else "#2A4A5C"
    house = (rect(104, DECK - 34, 42, 30, "#F4EFE3", 2) + rect(100, DECK - 50, 50, 17, "#F4EFE3", 2)
             + "".join(rect(104 + i * 9, DECK - 46, 6.5, 7, "#2A4A5C", 1) for i in range(5))
             + "".join(circle(112 + i * 13, DECK - 20, 2.6, window) for i in range(3))
             + rect(110, DECK - 66, 16, 16, CRANE) + rect(110, DECK - 66, 16, 5, "#1B2A31"))
    tier = "".join(container(x, DECK - CH, CW, CH, c, l) for x, (l, c) in zip(SLOTS, BASE))
    vessel = g(house + tier + "".join(cargo) + hull, ship)

    defs = f'<clipPath id="below"><rect x="-20" y="{BEAM+12}" width="110" height="260"/></clipPath>'
    return quay + legs + "".join(stack), vessel, lifting + beam, defs


def skyline(t, x0, x1, base):
    """Istanbul silhouette: hills, Galata Tower, a mosque and the Bosphorus Bridge."""
    def X(f):
        return x0 + (x1 - x0) * f
    span = x1 - x0
    hills = f"M{n(X(0.))} {base}V{base-22}"
    for i in range(1, 25):
        f = i / 24
        hills += f"L{n(X(f))} {n(base - 20 - 11 * math.sin(f * 7 + 1) - 6 * math.sin(f * 17))}"
    out = path(hills + f"V{base}Z", t["hill"])
    k = X(.33) if span > 600 else X(.1)
    out += path(f"M{n(k-7)} {base}V{base-60}h-2v-5h18v5h-2V{base}H{n(k-7)}ZM{n(k-8)} {base-66}L{n(k)} {base-86}L{n(k+8)} {base-66}Z", t["hill"])
    q = X(.2) if span > 600 else X(.3)
    out += path(f"M{n(q-20)} {base-20}V{base-44}H{n(q-15)}A15 15 0 0 1 {n(q+15)} {base-44}H{n(q+20)}V{base-20}Z", t["hill"])
    for d in (-30, 30):
        out += path(f"M{n(q+d-1.6)} {base-18}V{base-70}L{n(q+d)} {base-80}L{n(q+d+1.6)} {base-70}V{base-18}Z", t["hill"])
    return out


def bridge(t, m, x0, x1, deck):
    """Suspension bridge with traffic lights crossing it."""
    a, b = x0 + (x1 - x0) * .24, x0 + (x1 - x0) * .80
    top, c = deck - 82, t["far"]
    def cable(x):
        if x < a: return top + (deck - top) * (a - x) / (a - x0)
        if x > b: return top + (deck - top) * (x - b) / (x1 - b)
        u = (x - a) / (b - a) * 2 - 1
        return deck - 8 - (deck - 8 - top) * u * u
    xs = [x0 + i * 9 for i in range(int((x1 - x0) / 9) + 1)]
    out = path("M" + "L".join(f"{n(float(x))} {n(cable(x))}" for x in xs), stroke=c, sw=2)
    out += path("".join(f"M{n(float(x))} {n(cable(x))}V{deck}" for x in xs), stroke=c, sw=.8)
    out += "".join(rect(x - 3, top - 4, 6, deck + 30 - top, c) for x in (a, b)) + rect(x0, deck, x1 - x0, 4, c)
    for i in range(4):
        cls = m.track(13, [(0, move(0)), (13, move(x1 - x0))], timing="linear", delay=-i * 3.3)
        out += g(circle(x0, deck - 2, 1.8, t["lamp"]), cls)
    return out


def waves(t, m, w, y, color, amp, length, secs, h, flip=1):
    d = f"M{-length} {y}" + "".join(f"q{length/4} {-amp} {length/2} 0t{length/2} 0" for _ in range(w // length + 2))
    cls = m.track(secs, [(0, move(0)), (secs, move(length * flip))], timing="linear")
    return g(path(d + f"V{h}H{-length}Z", color), cls)


def gull(t, m, x, y, s, secs, delay):
    fly = m.track(secs, [(0, move(0, 0)), (secs / 2, move(46, -14)), (secs, move(0, 0))], delay=delay)
    flap = m.track(.9, [(0, "scaleY(1)"), (.45, "scaleY(.35)"), (.9, "scaleY(1)")], delay=delay)
    wing = path(f"M{-9*s} {-3*s}Q{-4*s} {-7*s} 0 0Q{4*s} {-7*s} {9*s} {-3*s}", stroke=t["ink"], sw=1.6,
                extra='stroke-linecap="round" opacity=".7"')
    return g(g(g(wing, flap), extra=f'transform="translate({x},{y})"'), fly)


def harbour(t, narrow):
    m = Motion()
    w, h, ox, oy, k = (400, 424, 42, 384, .84) if narrow else (900, 318, 474, 276, 1)
    right, left = (w - ox) / k, -ox / k
    back, vessel, front, defs = harbour_scene(t, m, left, right)
    night = t["ink"] == "#F4EFE3"

    sky = rect(0, 0, w, h, "url(#sky)")
    sx, sy = (350, 46) if narrow else (852, 44)
    sky += circle(sx, sy, 17, t["sun"])
    if night:
        sky += circle(sx - 7, sy - 4, 15, t["sky"])
        pts = [(.07, .09), (.44, .07), (.52, .2), (.61, .08), (.7, .15), (.8, .06), (.97, .3), (.47, .36), (.03, .4)]
        sky += "".join(circle(w * a, h * b * (.5 if narrow else 1), 1.1, t["ink"], f'opacity="{.35 + .1 * (i % 4)}"')
                       for i, (a, b) in enumerate(pts))
    horizon = oy - 2
    far = bridge(t, m, *((-30, 430, oy - 52) if narrow else (400, 930, oy - 50))) + skyline(t, 0, w, horizon)

    ferry = (path("M0 -7H46L42 0H4Z", "#F4EFE3") + rect(6, -13, 32, 6, "#F4EFE3", 1) + rect(12, -18, 18, 5, "#F4EFE3", 1)
             + rect(19, -25, 5, 8, BOX["ochre"]) + rect(19, -25, 5, 2, "#1B2A31") + path("M8 -10H36", stroke="#2A4A5C", sw=2, extra='stroke-dasharray="3 2"'))
    sail = m.track(46, [(0, move(-60)), (46, move(w * .72))], timing="linear", delay=-20)
    ferry = g(g(ferry, extra=f'transform="translate(0,{oy + 2})"'), sail, '')

    def local(s):
        return g(s, extra=f'transform="translate({ox},{oy}) scale({k})"')

    sea = rect(0, oy - 2, w, h - oy + 2, t["sea"])
    body = (sky + far + sea + ferry + local(back) + waves(t, m, w, oy + 8, t["sea"], 3, 60, 7, h)
            + local(vessel) + local(front) + waves(t, m, w, oy + 15, t["sea2"], 4, 80, 5, h))

    if narrow:
        x = 22
        head = (text(x, 56, "Enes Çelebi", 46, t["ink"], "display")
                + text(x, 84, "Backend & DevOps Engineer", 21, t["accent"], "strong")
                + text(x, 114, "I build backend systems, then run the", 17, t["soft"])
                + text(x, 136, "pipelines and servers that ship them.", 17, t["soft"]))
        gulls = gull(t, m, 250, 168, .9, 11, 0)
    else:
        x = 36
        head = (text(x, 78, "Enes Çelebi", 58, t["ink"], "display")
                + text(x, 110, "Backend & DevOps Engineer", 24, t["accent"], "strong")
                + text(x, 144, "I build backend systems, then run the", 18, t["soft"])
                + text(x, 168, "pipelines and servers that ship them.", 18, t["soft"]))
        gulls = gull(t, m, 408, 66, 1, 12, 0) + gull(t, m, 440, 92, .7, 9, -3)
    defs += (f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset=".25" stop-color="{t["sky"]}"/>'
             f'<stop offset=".9" stop-color="{t["glow"]}"/></linearGradient>'
             f'<clipPath id="frame"><rect width="{w}" height="{h}" rx="12"/></clipPath>')
    return svg(w, h, "Enes Çelebi, Backend and DevOps Engineer. A harbour crane in Istanbul loads Linta AI, ArkelOps "
               "and CityPortal onto a container ship named Production.",
               g(body + gulls + head, extra='clip-path="url(#frame)"'), m, defs)


# ---------------------------------------------------------------- experience map

ROUTE = [(28.98, 41.0), (28.2, 40.75), (26.9, 40.5), (26.1, 39.95), (25.4, 39.0), (24.6, 37.9), (23.6, 36.7), (22.6, 36.0),
         (20.5, 35.9), (17.5, 36.2), (14.5, 36.2), (12.2, 37.0), (10.8, 37.95), (8.6, 38.3), (6.0, 39.2), (4.6, 40.6), (2.3, 41.35)]


def smooth(pts, per=8):
    """Catmull-Rom curve through the waypoints."""
    p = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for j in range(per):
            u = j / per
            out.append(tuple(.5 * (2 * b[z] + (c[z] - a[z]) * u + (2 * a[z] - 5 * b[z] + 4 * c[z] - d[z]) * u * u
                                   + (3 * b[z] - a[z] - 3 * c[z] + d[z]) * u ** 3) for z in (0, 1)))
    return out + [pts[-1]]


def voyage(t, narrow):
    m = Motion()
    w, h = (400, 262) if narrow else (900, 290)
    lon0, scale, lat_mid = (-.6, 10.6, 39.8) if narrow else (-6.5, 20.4, 39.6)
    mid = math.log(math.tan(math.pi / 4 + math.radians(lat_mid) / 2))

    def proj(lon, lat):
        yy = math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
        return (lon - lon0) * scale, h / 2 - math.degrees(yy - mid) * scale

    land = ""
    for ring in json.loads((ROOT / "mediterranean.json").read_text()):
        pts, last = [], None
        for p in ring:
            q = proj(*p)
            if last is None or math.hypot(q[0] - last[0], q[1] - last[1]) > (1.1 if narrow else 1.3):
                pts.append(q)
                last = q
        if len(pts) > 3:
            land += "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"

    grid = "".join(f"M{n(proj(lon, 40)[0])} 0V{h}" for lon in range(-5, 45, 5))
    grid += "".join(f"M0 {n(proj(0, lat)[1])}H{w}" for lat in range(30, 50, 5))

    pts = smooth([proj(*p) for p in ROUTE])
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    lens = [0]
    for a, b in zip(pts, pts[1:]):
        lens.append(lens[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    size = lens[-1]

    # Out to Barcelona, pause, and back to Istanbul.
    total, out_t, stay, back_t = 20, 7.5, 2, 7.5
    frames = [(l / size * out_t + .5, p) for l, p in zip(lens, pts)][::2] + [(.5 + out_t, pts[-1])]
    frames += [(.5 + out_t + stay + (1 - l / size) * back_t, p) for l, p in list(zip(lens, pts))[::-1]][::2]
    sail = m.track(total, [(0, move(*pts[0]))] + [(s, move(*p)) for s, p in frames] + [(total, move(*pts[0]))], timing="linear")
    draw = m.track(total, [(0, n(size)), (.5, n(size)), (.5 + out_t, "0"), (18.6, "0"), (18.61, n(size)), (total, n(size))], "stroke-dashoffset", "linear")
    b = 1 if not narrow else .8
    boat = g(path("M-13 0H13L9 7H-9Z", BOX["red"]) + rect(-9, -5, 6, 5, "#F4EFE3") + rect(-2, -5, 5, 5, BOX["ochre"])
             + rect(3.5, -5, 5, 5, BOX["blue"]), extra=f'transform="scale({b})"')

    def port(x, y, color, delay):
        cls = m.track(3, [(0, "1"), (1.5, ".15"), (3, "1")], "opacity", delay=delay)
        return g(circle(x, y, 11, color, 'fill-opacity=".3"'), cls) + circle(x, y, 5.5, color, f'stroke="{t["chart"]}" stroke-width="1.5"')

    def sign(x, y, year, name, place, anchor, to):
        fs, ps = (17, 13.5) if narrow else (21, 15)
        line = path(f"M{n(float(x))} {n(float(y + 8))}L{n(to[0])} {n(to[1])}", stroke=t["ink"], sw=1, extra='opacity=".55"') if to else ""
        return (line + text(x, y - fs - 1, year, ps, t["accent"], "strong", anchor) + text(x, y, name, fs, t["ink"], "strong", anchor)
                + text(x, y + ps + 3, place, ps, t["soft"], "body", anchor))

    ist, bcn = proj(28.98, 41.0), proj(2.17, 41.39)
    if narrow:
        signs = (sign(14, 52, "2025", "DpointGroup", "Barcelona", "start", None)
                 + sign(386, 42, "2026 – now", "TECHNATOLIA", "Istanbul", "end", None)
                 + sign(388, 166, "2024", "Özgür Yazılım", "Türkiye", "end", None))
    else:
        signs = (sign(bcn[0] - 18, bcn[1] - 34, "2025", "DpointGroup", "Barcelona", "end", None)
                 + sign(ist[0] + 24, ist[1] - 44, "2026 – now", "TECHNATOLIA", "Istanbul", "start", None)
                 + sign(ist[0] + 24, ist[1] + 52, "2024", "Özgür Yazılım", "Türkiye", "start", None))
    body = (rect(0, 0, w, h, t["chart"]) + path(grid, stroke=t["coast"], sw=.6, extra='opacity=".35"')
            + path(land, t["land"], t["coast"], .9, 'stroke-linejoin="round"')
            + path(d, stroke=t["accent"], sw=1.6, extra='stroke-dasharray="2 6" stroke-linecap="round" opacity=".65"')
            + path(d, stroke=t["accent"], sw=2.4, extra=f'class="{draw}" stroke-dasharray="{n(size)}" stroke-linecap="round"')
            + port(*bcn, BOX["ochre"], 0) + port(*ist, BOX["red"], -1.5) + signs
            + g(boat, sail, f'transform="translate({n(pts[0][0])},{n(pts[0][1])})"'))
    return svg(w, h, "Map of the Mediterranean. 2024 Özgür Yazılım in Türkiye, 2025 DpointGroup in Barcelona, "
               "2026 to now TECHNATOLIA in Istanbul.", g(body, extra='clip-path="url(#frame)"'), m,
               f'<clipPath id="frame"><rect width="{w}" height="{h}" rx="12"/></clipPath>')


# ---------------------------------------------------------------- delivery and runtime lines

SHIP = [("Commit", "Path filter picks", "changed services"), ("Test", "Testcontainers with", "real PostgreSQL"),
        ("Scan", "Semgrep and Trivy", "block bad builds"), ("Package", "Multi-stage Docker", "images on GHCR"),
        ("Release", "Self-hosted runners", "on Linux")]
SERVE = [("Client", "Web, mobile", "and desktop"), ("Access", "Keycloak login,", "Redis rate limits"),
         ("API", ".NET 10 with", "MCP tools"), ("Guardrails", "Prompt Guard 2", "checks input"),
         ("Model", "vLLM on GPUs,", "Qdrant search")]


def pipeline(t, narrow):
    """Two lines. On the delivery line a good build goes all the way and a bad one stops at Scan."""
    m = Motion()
    w, h = (400, 528) if narrow else (900, 324)
    total = 16
    if narrow:
        gap, at = 100, lambda r, i: (28 + r * 196, 78 + i * 100)
    else:
        gap, at = 184, lambda r, i: (72 + i * 184, 76 + r * 156)

    def along(v):
        return move(0, v) if narrow else move(v, 0)

    body = ""
    for r, (title, stops, color) in enumerate([("How a change ships", SHIP, t["ok"]), ("How a request is served", SERVE, t["run"])]):
        (x0, y0), (x1, y1) = at(r, 0), at(r, 4)
        body += text(x0 - 12 if narrow else x0 - 40, y0 - 44, title, 17 if narrow else 19, t["page"], "strong")
        body += path(f"M{x0} {y0}L{x1} {y1}", stroke=color, sw=6, extra='stroke-linecap="round" opacity=".38"')
        if r:
            for i in range(7):
                cls = m.track(5.6, [(0, along(0)), (5.6, along(gap * 4))], timing="linear", delay=-i * .8)
                body += g(circle(x0, y0, 3.4, color), cls)
        for i, (name, a, b) in enumerate(stops):
            x, y = at(r, i)
            body += circle(x, y, 11, t["node"], f'stroke="{color}" stroke-width="3"')
            if not r:
                hit = 1 + i * 1.6
                on = m.track(total, [(0, "0"), (hit, "0"), (hit + .25, "1"), (8.6, "1"), (9, "0"), (16, "0")], "opacity", "linear")
                body += g(circle(x, y, 12.5, color) + path(f"M{x-5} {y+.5}l3.500 3.500L{x+5.5} {y-4}", stroke=t["node"], sw=2.6,
                          extra='stroke-linecap="round" stroke-linejoin="round"'), on)
                if i < 2:
                    hit = 9.8 + i * 1.6
                    on = m.track(total, [(0, "0"), (hit, "0"), (hit + .25, "1"), (15.4, "1"), (15.8, "0"), (16, "0")], "opacity", "linear")
                    body += g(circle(x, y, 12.5, color) + path(f"M{x-5} {y+.5}l3.500 3.500L{x+5.5} {y-4}", stroke=t["node"], sw=2.6,
                              extra='stroke-linecap="round" stroke-linejoin="round"'), on, 'opacity="0"')
                if i == 2:
                    on = m.track(total, [(0, "0"), (13, "0"), (13.2, "1"), (15.4, "1"), (15.8, "0"), (16, "0")], "opacity", "linear")
                    body += g(circle(x, y, 12.5, t["bad"]) + path(f"M{x-4.5} {y-4.5}l9 9M{x+4.5} {y-4.5}l-9 9", stroke=t["node"], sw=2.6,
                              extra='stroke-linecap="round"'), on, 'opacity="0"')
            else:
                body += circle(x, y, 4, color)
            if narrow:
                body += (text(x + 24, y + 1, name, 17, t["page"], "strong") + text(x + 24, y + 20, a, 14, t["page2"])
                         + text(x + 24, y + 37, b, 14, t["page2"]))
            else:
                body += (text(x, y + 36, name, 18, t["page"], "strong", "middle") + text(x, y + 56, a, 14.5, t["page2"], "body", "middle")
                         + text(x, y + 74, b, 14.5, t["page2"], "body", "middle"))
    x0, y0 = at(0, 0)
    good, bad = [(0, along(0))], [(0, along(0)), (9.2, along(0))]
    for i in range(5):
        good += [(.6 + i * 1.6, along(gap * i)), (1.3 + i * 1.6, along(gap * i))]
    for i in range(3):
        bad += [(9.4 + i * 1.6, along(gap * i)), (10.1 + i * 1.6, along(gap * i))]
    good.append((16, along(gap * 4)))
    bad += [(13.4, along(gap * 2)), (16, along(gap * 2))]
    show = m.track(total, [(0, "0"), (.3, "1"), (8.5, "1"), (8.9, "0"), (16, "0")], "opacity", "linear")
    show2 = m.track(total, [(0, "0"), (9, "0"), (9.3, "1"), (15, "1"), (15.5, "0"), (16, "0")], "opacity", "linear")
    bx, by = (x0 - 17, y0 - 34) if not narrow else (x0 - 17, y0 - 30)
    body += g(g(container(bx, by, 34, 17, "ochre"), m.track(total, good)), show) + g(g(container(bx, by, 34, 17, "red"), m.track(total, bad)), show2, 'opacity="0"')
    return svg(w, h, "How a change ships: commit, test, scan, package, release. Builds that fail the security scan stop there. "
               "How a request is served: client, access, API, guardrails, model.", body, m)


# ---------------------------------------------------------------- toolbox

YARD = [("Ship", "red", ["Docker", "Kubernetes", "GitHub Actions", "GitLab CI", "Linux", "Nginx"]),
        ("Observe", "ochre", ["Prometheus", "Grafana", "OpenTelemetry", "Zipkin"]),
        ("Build", "blue", ["ASP.NET Core", "Spring Boot", "FastAPI", "C# · Java · Python"]),
        ("Store", "green", ["PostgreSQL", "Kafka", "Redis", "MongoDB", "Qdrant"]),
        ("Secure", "slate", ["Keycloak", "Trivy", "Semgrep", "RSA JWT"])]


def yard(t, narrow):
    """Container yard: one stack per area, with the next container still on the crane."""
    m = Motion()
    body = ""
    swing = m.track(5, [(0, "rotate(-2.2deg)"), (2.5, "rotate(2.2deg)"), (5, "rotate(-2.2deg)")])
    if narrow:
        w, y = 400, 4
        ch = 36
        for name, color, items in YARD + [("Learning next", "cream", ["CKA", "Go"])]:
            cols = 2 if len(items) % 3 else 3
            cw = (392 - 4 * (cols - 1)) / cols
            if len(items) == 5:  # two wide, then three
                spots = [(c, 0, 2) for c in range(2)] + [(c, 1, 3) for c in range(3)]
            else:
                spots = [(i % cols, i // cols, cols) for i in range(len(items))]
            body += text(4, y + 17, name, 18, t["page"], "strong")
            y += 26
            for item, (c, r, k) in zip(items, spots):
                cw = (392 - 4 * (k - 1)) / k
                body += container(4 + c * (cw + 4), y + r * (ch + 3), cw, ch, color, item, 17.5)
            y += (spots[-1][1] + 1) * (ch + 3) + 13
        h = y
        return svg(w, h, yard_label(), body, m)
    w, h = 900, 318
    cw, ch, floor = 164, 36, 278
    body += rect(0, floor, w, 5, t["rule"], 2)
    for c, (name, color, items) in enumerate(YARD):
        x = 8 + c * 180
        for i, item in enumerate(items[::-1]):
            body += container(x, floor - (i + 1) * (ch + 1), cw, ch, color, item, 18)
        body += text(x + cw / 2, floor + 28, name, 18, t["page"], "strong", "middle")
    # Crane rail with the container that arrives next.
    body += rect(190, 6, 710, 7, CRANE, 1) + path("M" + "M".join(f"{x} 13v5" for x in range(200, 900, 20)), stroke=CRANE2, sw=2)
    ride = m.track(18, [(0, move(0)), (8, move(330)), (9.5, move(330)), (16.5, move(0)), (18, move(0))])
    nxt = (path("M30 12V42M134 12V42", stroke=t["page2"], sw=1.4) + rect(22, 40, 120, 5, CRANE, 1)
           + container(0, 45, cw, ch, "cream", "Next: CKA, then Go", 18))
    hook = rect(20, 10, 124, 8, CRANE2, 2) + g(nxt, swing, 'style="transform-origin:82px 12px"')
    body += g(g(hook, ride), extra='transform="translate(192,0)"')
    return svg(w, h, yard_label(), body, m)


def yard_label():
    return ". ".join(f"{a}: {', '.join(i)}" for a, _, i in YARD) + ". Learning next: CKA, then Go."


FIGURES = {"harbour": harbour, "voyage": voyage, "pipeline": pipeline, "yard": yard}


def build():
    return {f"{name}-{size}-{theme}.svg": fn(t, size == "narrow")
            for theme, t in THEMES.items() for size in ("wide", "narrow") for name, fn in FIGURES.items()}


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in build().items():
        (OUT / name).write_text(content, encoding="utf-8")
        print(f"{len(content) // 1024:4d} KB  {name}")
