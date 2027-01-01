"""Small SVG toolkit: outlined text, keyframe timelines and the document wrapper.

Text is converted to outlines because an SVG shown through <img> cannot load
web fonts. This way every device draws the same letters.
"""

from functools import lru_cache
from html import escape
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

FONTS = Path(__file__).resolve().parent / "fonts"
FACES = {"body": "Barlow-Medium", "strong": "Barlow-SemiBold",
         "label": "BarlowCondensed-SemiBold", "display": "BarlowCondensed-Bold"}


def n(v):
    """Short number for path data."""
    return f"{v:.2f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


@lru_cache
def _face(name):
    path = FONTS / f"{FACES[name]}.ttf"
    tt = TTFont(path)
    return tt, tt.getGlyphSet(), hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))


def _shape(s, face):
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(_face(face)[2], buf)
    return buf


def width(s, size, face="body", track=0):
    tt = _face(face)[0]
    adv = sum(p.x_advance for p in _shape(s, face).glyph_positions)
    return adv * size / tt["head"].unitsPerEm + track * (len(s) - 1)


_used = {}  # glyph id -> outline, collected per drawing and written once into <defs>


def text(x, y, s, size, fill, face="body", anchor="start", track=0):
    tt, glyphs, _ = _face(face)
    k = size / tt["head"].unitsPerEm
    x -= {"start": 0, "middle": .5, "end": 1}[anchor] * width(s, size, face, track)
    buf, pos_x, out = _shape(s, face), 0, ""
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gid = f"{face[0]}{face[-1]}{info.codepoint}"
        if gid not in _used:
            pen = SVGPathPen(glyphs, ntos=lambda v: str(round(v)))
            glyphs[tt.getGlyphName(info.codepoint)].draw(pen)
            _used[gid] = pen.getCommands()
        if _used[gid]:
            out += f'<use href="#{gid}" x="{round(pos_x + pos.x_offset)}"/>'
        pos_x += pos.x_advance + track / k
    return f'<g fill="{fill}" transform="translate({x:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})">{out}</g>'


def rect(x, y, w, h, fill, rx=0, extra=""):
    r = f' rx="{n(rx)}"' if rx else ""
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"{r} fill="{fill}" {extra}/>'


def path(d, fill="none", stroke="", sw=1.5, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{s} {extra}/>'


def circle(x, y, r, fill, extra=""):
    return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{fill}" {extra}/>'


def g(body, cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f"<g{c} {extra}>{body}</g>"


class Motion:
    """Collects CSS animations. Nothing moves when the visitor prefers reduced motion,
    so every drawing must look complete at its base position."""

    def __init__(self):
        self.css, self.count = [], 0

    def track(self, total, frames, prop="transform", timing="ease-in-out", delay=0):
        """frames: [(second, css value)], returns the class name."""
        self.count += 1
        name = f"m{self.count}"
        steps = "".join(f"{t / total * 100:.3f}%{{{prop}:{v}}}" for t, v in frames)
        self.css.append(f"@keyframes {name}{{{steps}}}"
                        f".{name}{{animation:{name} {total}s {timing} {delay}s infinite}}")
        return name

    def style(self):
        return ("<style>@media (prefers-reduced-motion:no-preference){" + "".join(self.css)
                + "}</style>") if self.css else ""


def move(x=0, y=0):
    return f"translate({n(float(x))}px,{n(float(y))}px)"


def svg(w, h, label, body, motion=None, defs=""):
    defs += "".join(f'<path id="{i}" d="{d}"/>' for i, d in _used.items() if d)
    _used.clear()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label)}">{motion.style() if motion else ""}'
            f"<defs>{defs}</defs>{body}</svg>\n")
