#!/usr/bin/env python3
"""Generate the hero and architecture SVGs used by README.md.

Everything else on the profile is plain Markdown, so it stays searchable,
selectable and readable on phones. Output: assets/profile/{hero,architecture}
-{wide,narrow}-{dark,light}.svg

Run: python scripts/build_profile.py
"""

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "profile"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": dict(bg="#0D1117", panel="#151B23", line="#3D444D", text="#F0F6FC",
                 soft="#B7BDC8", accent="#4493F8", ok="#3FB950"),
    "light": dict(bg="#FFFFFF", panel="#F6F8FA", line="#D1D9E0", text="#1F2328",
                  soft="#59636E", accent="#0969DA", ok="#1A7F37"),
}

REQUEST = [
    ("Clients", "Web, mobile, desktop"),
    ("Keycloak + Redis", "OIDC, rate limits"),
    (".NET 10 API", "MCP tools, SSE"),
    ("Guardrails", "Prompt Guard 2"),
    ("vLLM + Qdrant", "Multi-GPU, hybrid RAG"),
]
RELEASE = [
    ("Path filter", "Changed services only"),
    ("Testcontainers", "Real PostgreSQL"),
    ("Security scans", "Semgrep and Trivy"),
    ("Docker images", "Multi-stage, GHCR"),
    ("Linux production", "Self-hosted runners"),
]


def text(x, y, s, size, fill, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')


def svg(w, h, label, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label)}" font-family="{SANS}">'
            f"<style>{style}</style>{body}</svg>\n")


FLOW = ("@keyframes flow{to{stroke-dashoffset:-16}}.flow{stroke-dasharray:4 4;animation:flow 1.6s linear infinite}"
        "@media (prefers-reduced-motion:reduce){.flow{animation:none}}")


def hero(t, narrow):
    w, h = (400, 212) if narrow else (900, 200)
    x = 22 if narrow else 36
    b = [f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>']
    if narrow:
        b += [text(x, 58, "Enes Çelebi", 36, t["text"], 700),
              text(x, 88, "Backend & DevOps Engineer", 19, t["accent"], 600),
              text(x, 124, "I build backend systems and run them", 16, t["soft"]),
              text(x, 146, "in production, from API to deployment.", 16, t["soft"]),
              f'<circle cx="{x+5}" cy="179" r="5" fill="{t["ok"]}"/>',
              text(x + 18, 184, "Open to work · Istanbul, Türkiye", 15, t["text"], 600)]
    else:
        b += [text(x, 72, "Enes Çelebi", 46, t["text"], 700),
              text(x, 104, "Backend & DevOps Engineer", 21, t["accent"], 600),
              text(x, 137, "I build backend systems and run them in production,", 16, t["soft"]),
              text(x, 159, "from API design to deployment.", 16, t["soft"]),
              f'<circle cx="{w-290}" cy="59" r="5" fill="{t["ok"]}"/>',
              text(w - 276, 64, "Open to work", 16, t["text"], 600),
              text(w - 276, 94, "Istanbul, Türkiye", 16, t["soft"]),
              text(w - 276, 124, ".NET · Java / Spring · Python", 16, t["soft"]),
              text(w - 276, 154, "Docker · Linux · CI/CD", 16, t["soft"]),
              f'<path d="M{w-316} 40V160" stroke="{t["line"]}"/>']
    return svg(w, h, "Enes Çelebi, Backend & DevOps Engineer. Open to work. Istanbul, Türkiye.", "".join(b))


def node(t, x, y, w, h, item, color, last, sizes):
    stroke = color if last else t["line"]
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{t["bg"]}" stroke="{stroke}"/>'
            + text(x + w / 2, y + h / 2 - 5, item[0], sizes[0], t["text"], 600, "middle")
            + text(x + w / 2, y + h / 2 + 15, item[1], sizes[1], t["soft"], 400, "middle"))


def architecture(t, narrow):
    rows = [("How a request flows", REQUEST, t["accent"]), ("How a change ships", RELEASE, t["ok"])]
    if narrow:
        w, h = 400, 458
        b = [f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>']
        for c, (title, items, color) in enumerate(rows):
            x = 14 + c * 191
            b.append(text(x, 34, title, 15, color, 600))
            for i, item in enumerate(items):
                y = 50 + i * 83
                b.append(node(t, x, y, 181, 60, item, color, i == 4, (15, 13)))
                if i < 4:
                    b.append(f'<path class="flow" d="M{x+90} {y+60}v23" stroke="{color}" stroke-width="2"/>')
    else:
        w, h = 900, 250
        b = [f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>']
        for r, (title, items, color) in enumerate(rows):
            y = 46 + r * 112
            b.append(text(20, y - 14, title, 14, color, 600))
            for i, item in enumerate(items):
                x = 20 + i * 174
                b.append(node(t, x, y, 164 if i == 4 else 154, 64, item, color, i == 4, (15, 12.5)))
                if i < 4:
                    b.append(f'<path class="flow" d="M{x+154} {y+32}h20" stroke="{color}" stroke-width="2"/>')
    label = ("Linta AI. Request path: " + ", ".join(i[0] for i in REQUEST)
             + ". Release path: " + ", ".join(i[0] for i in RELEASE) + ".")
    return svg(w, h, label, "".join(b), FLOW)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for theme, t in THEMES.items():
        for size in ("wide", "narrow"):
            for name, fn in (("hero", hero), ("architecture", architecture)):
                (OUT / f"{name}-{size}-{theme}.svg").write_text(fn(t, size == "narrow"), encoding="utf-8")


if __name__ == "__main__":
    main()
