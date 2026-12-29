#!/usr/bin/env python3
"""Build minimal editorial assets for enescelebii GitHub Profile README (v2).

Generates:
  - assets/{dark,light}/header.svg          (unboxed Swiss editorial masthead)
  - assets/{dark,light}/architecture.svg    (unboxed wireframe system schematic)
  - assets/{dark,light}/preview-{site}.webp (minimal studio-framed live site previews)
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
RAW_SITES_DIR = REPO_ROOT.parent / "sites"

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"


@dataclass(frozen=True)
class Theme:
    name: str
    ink: str
    muted: str
    subtle: str
    rule: str
    accent: str
    accent_soft: str
    chrome_bg: tuple[int, int, int]
    chrome_border: tuple[int, int, int]
    chrome_dot: tuple[int, int, int]
    chrome_text: tuple[int, int, int]
    canvas_rgb: tuple[int, int, int]


THEMES = {
    "dark": Theme(
        name="dark",
        ink="#F0F6FC",
        muted="#8B949E",
        subtle="#6E7681",
        rule="#262C36",
        accent="#58A6FF",
        accent_soft="#3FB950",
        chrome_bg=(22, 27, 34),
        chrome_border=(48, 54, 61),
        chrome_dot=(62, 69, 79),
        chrome_text=(139, 148, 158),
        canvas_rgb=(13, 17, 23),
    ),
    "light": Theme(
        name="light",
        ink="#1F2328",
        muted="#57606A",
        subtle="#6E7781",
        rule="#D8DEE4",
        accent="#0969DA",
        accent_soft="#1A7F37",
        chrome_bg=(246, 248, 250),
        chrome_border=(208, 215, 222),
        chrome_dot=(196, 204, 212),
        chrome_text=(87, 96, 106),
        canvas_rgb=(255, 255, 255),
    ),
}


def esc(text: str) -> str:
    return escape(text, quote=True)


# ---------------------------------------------------------------------------
# 1. UNBOXED EDITORIAL MASTHEAD (900 x 122) — Zero border box, zero cliché pills
# ---------------------------------------------------------------------------
def build_header_svg(t: Theme) -> str:
    w, h = 900, 122
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img">
  <style>
    @keyframes driftA {{
      0% {{ stroke-dashoffset: 36; }}
      100% {{ stroke-dashoffset: 0; }}
    }}
    @keyframes driftB {{
      0% {{ stroke-dashoffset: 0; }}
      100% {{ stroke-dashoffset: 36; }}
    }}
    .trace-a {{
      stroke-dasharray: 4 32;
      animation: driftA 4.2s linear infinite;
    }}
    .trace-b {{
      stroke-dasharray: 4 32;
      animation: driftB 5.6s linear infinite;
    }}
    @media (prefers-reduced-motion: reduce) {{
      .trace-a, .trace-b {{ animation: none; stroke-dasharray: none; opacity: 0.35; }}
    }}
  </style>

  <!-- Quiet editorial typography directly on GitHub canvas -->
  <text x="0" y="46" font-family="{FONT_SANS}" font-size="36" font-weight="700" letter-spacing="-1.0" fill="{t.ink}">Enes Çelebi</text>
  <text x="2" y="76" font-family="{FONT_SANS}" font-size="15.5" font-weight="400" fill="{t.muted}">Backend &amp; DevOps Engineer<tspan dx="10" fill="{t.subtle}">/</tspan><tspan dx="10" fill="{t.muted}">Distributed Systems &amp; Cloud Infrastructure</tspan></text>
  <text x="2" y="99" font-family="{FONT_MONO}" font-size="11.5" fill="{t.subtle}">Istanbul, Türkiye  ·  Architecture &amp; DevOps Lead @ TECHNATOLIA</text>

  <!-- Quiet minimalist geometric signal traces on right (no boxes, no noise) -->
  <g transform="translate(658, 22)">
    <line x1="0" y1="14" x2="242" y2="14" stroke="{t.rule}" stroke-width="1"/>
    <line x1="0" y1="14" x2="242" y2="14" stroke="{t.accent}" stroke-width="1.3" stroke-linecap="round" class="trace-a"/>
    <circle cx="0" cy="14" r="2.2" fill="{t.subtle}"/>
    <circle cx="96" cy="14" r="2.6" fill="{t.accent}"/>
    <circle cx="242" cy="14" r="2.2" fill="{t.subtle}"/>

    <line x1="36" y1="40" x2="242" y2="40" stroke="{t.rule}" stroke-width="1"/>
    <line x1="36" y1="40" x2="242" y2="40" stroke="{t.accent_soft}" stroke-width="1.3" stroke-linecap="round" class="trace-b"/>
    <circle cx="36" cy="40" r="2.2" fill="{t.subtle}"/>
    <circle cx="164" cy="40" r="2.6" fill="{t.accent_soft}"/>
    <circle cx="242" cy="40" r="2.2" fill="{t.subtle}"/>

    <line x1="72" y1="66" x2="242" y2="66" stroke="{t.rule}" stroke-width="1"/>
    <circle cx="72" cy="66" r="2.2" fill="{t.subtle}"/>
    <circle cx="206" cy="66" r="2.2" fill="{t.subtle}"/>
    <circle cx="242" cy="66" r="2.2" fill="{t.subtle}"/>

    <path d="M96 14 L96 40 M164 40 L164 66" stroke="{t.rule}" stroke-width="1" stroke-dasharray="2 3"/>
  </g>

  <line x1="0" y1="{h - 1}" x2="{w}" y2="{h - 1}" stroke="{t.rule}" stroke-width="1"/>
</svg>
"""


# ---------------------------------------------------------------------------
# 2. UNBOXED WIREFRAME ARCHITECTURE SCHEMATIC (900 x 230)
#    Clean O'Reilly / Stripe engineering diagram — NO dark box wall, NO pill soup
# ---------------------------------------------------------------------------
def build_architecture_svg(t: Theme) -> str:
    w, h = 900, 230
    node_w = 152
    node_h = 54
    gap = 35

    def row_svg(
        y_label: int,
        title: str,
        nodes: list[tuple[str, str, bool]],
        line_accent: str,
        cls: str,
        marker: str,
    ) -> str:
        y_box = y_label + 14
        out = [
            f'<text x="0" y="{y_label}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" '
            f'letter-spacing="0.9" fill="{t.subtle}">{esc(title)}</text>'
        ]
        for idx, (primary, secondary, emphasized) in enumerate(nodes):
            x = idx * (node_w + gap)
            stroke_c = line_accent if emphasized else t.rule
            sw = "1.35" if emphasized else "1"
            out.append(
                f'<rect x="{x + 0.5}" y="{y_box + 0.5}" width="{node_w - 1}" height="{node_h - 1}" rx="6" '
                f'fill="none" stroke="{stroke_c}" stroke-width="{sw}"/>'
                f'<text x="{x + 12}" y="{y_box + 23}" font-family="{FONT_SANS}" font-size="12.2" '
                f'font-weight="600" fill="{t.ink}">{esc(primary)}</text>'
                f'<text x="{x + 12}" y="{y_box + 41}" font-family="{FONT_MONO}" font-size="10" '
                f'fill="{t.muted}">{esc(secondary)}</text>'
            )
            if idx < len(nodes) - 1:
                x1 = x + node_w + 3
                x2 = x + node_w + gap - 4
                ym = y_box + node_h / 2
                out.append(
                    f'<line x1="{x1}" y1="{ym:.1f}" x2="{x2}" y2="{ym:.1f}" stroke="{t.rule}" stroke-width="1"/>'
                    f'<line x1="{x1}" y1="{ym:.1f}" x2="{x2}" y2="{ym:.1f}" stroke="{line_accent}" '
                    f'stroke-width="1.35" class="{cls}" marker-end="url(#{marker})"/>'
                )
        return "\n".join(out)

    runtime_nodes = [
        ("Clients", "Web · Mobile · Desktop", False),
        ("Edge & Auth", "Keycloak · Redis", False),
        (".NET 10 Core", "API · Orchestrator · MCP", True),
        ("LLM Guardrails", "Prompt Guard 2 <15ms", True),
        ("AI & RAG", "Multi-GPU vLLM · Qdrant", False),
    ]
    delivery_nodes = [
        ("Monorepo CI", "paths-filter matrix", False),
        ("Integration", "Testcontainers PG", False),
        ("Security Gate", "Semgrep · Trivy · Leaks", True),
        ("Artifacts", "Docker · GHCR SemVer", False),
        ("Production", "Self-Hosted Linux", False),
    ]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img">
  <style>
    @keyframes sigFlow {{
      from {{ stroke-dashoffset: 18; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    .sig-a {{
      stroke-dasharray: 3 6;
      animation: sigFlow 1.8s linear infinite;
    }}
    .sig-b {{
      stroke-dasharray: 3 6;
      animation: sigFlow 2.2s linear infinite;
    }}
    @media (prefers-reduced-motion: reduce) {{
      .sig-a, .sig-b {{ animation: none; stroke-dasharray: none; }}
    }}
  </style>
  <defs>
    <marker id="mA" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M1 1.5L7 4L1 6.5" fill="none" stroke="{t.accent}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <marker id="mB" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M1 1.5L7 4L1 6.5" fill="none" stroke="{t.accent_soft}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
  </defs>

  {row_svg(18, "LINTA AI · DISTRIBUTED RUNTIME", runtime_nodes, t.accent, "sig-a", "mA")}
  <line x1="0" y1="112" x2="{w}" y2="112" stroke="{t.rule}" stroke-width="1" stroke-dasharray="2 4"/>
  {row_svg(138, "DEVSECOPS · AUTOMATED RELEASE PIPELINE", delivery_nodes, t.accent_soft, "sig-b", "mB")}
</svg>
"""


# ---------------------------------------------------------------------------
# 3. MINIMAL STUDIO-FRAMED LIVE SITE PREVIEWS (Real screenshots -> crisp WebP)
# ---------------------------------------------------------------------------
def load_mono_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for candidate in (
        r"C:\Windows\Fonts\consola.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arial.ttf",
    ):
        p = Path(candidate)
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def build_framed_preview(
    src_png: Path,
    dst_webp: Path,
    domain: str,
    target_w: int,
    target_h: int,
    t: Theme,
    crop_box: tuple[float, float, float, float] | None = None,
) -> None:
    """Frame a live production screenshot in an ultra-clean minimal browser window."""
    bar_h = 34 if target_w >= 1100 else 32
    radius = 12

    src = Image.open(src_png).convert("RGB")
    if crop_box is not None:
        sw, sh = src.size
        src = src.crop(
            (
                int(sw * crop_box[0]),
                int(sh * crop_box[1]),
                int(sw * crop_box[2]),
                int(sh * crop_box[3]),
            )
        )

    # Fit full screenshot width edge-to-edge (zero horizontal cropping of logos/headlines)
    inner_w = target_w - 2
    inner_h = target_h - bar_h - 2
    scale = inner_w / src.width
    resized_h = round(src.height * scale)
    resized = src.resize((inner_w, resized_h), Image.Resampling.LANCZOS)
    if resized_h >= inner_h:
        cropped = resized.crop((0, 0, inner_w, inner_h))
    else:
        # Fallback if source is shorter than target inner_h: scale by height cleanly
        scale_h = inner_h / src.height
        resized = src.resize((round(src.width * scale_h), inner_h), Image.Resampling.LANCZOS)
        left = max(0, (resized.width - inner_w) // 2)
        cropped = resized.crop((left, 0, left + inner_w, inner_h))

    # Composite with crisp rounded mask directly on transparent RGBA
    canvas = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))

    # Full rounded window body
    window = Image.new("RGBA", (target_w, target_h), (*t.chrome_bg, 255))
    window.paste(cropped.convert("RGBA"), (1, bar_h + 1))

    # Draw subtle chrome bar divider & window controls
    draw = ImageDraw.Draw(window)
    draw.line([(1, bar_h), (target_w - 2, bar_h)], fill=(*t.chrome_border, 255), width=1)

    # Three quiet monochrome window dots
    cy = bar_h // 2
    for idx in range(3):
        cx = 16 + idx * 14
        draw.ellipse([(cx - 3.5, cy - 3.5), (cx + 3.5, cy + 3.5)], fill=(*t.chrome_dot, 255))

    # Centered quiet domain label
    font = load_mono_font(13 if target_w >= 1100 else 12)
    bbox = draw.textbbox((0, 0), domain, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(
        ((target_w - tw) / 2, (bar_h - th) / 2 - 1),
        domain,
        fill=(*t.chrome_text, 255),
        font=font,
    )

    # Rounded clip mask (2x supersampled for razor-smooth anti-aliased corners)
    ss = 2
    mask_hi = Image.new("L", (target_w * ss, target_h * ss), 0)
    mdraw = ImageDraw.Draw(mask_hi)
    mdraw.rounded_rectangle(
        [(0, 0), (target_w * ss - 1, target_h * ss - 1)],
        radius=radius * ss,
        fill=255,
    )
    mask = mask_hi.resize((target_w, target_h), Image.Resampling.LANCZOS)

    canvas.paste(window, (0, 0), mask)

    # Crisp 1px outer border on rounded frame
    border_hi = Image.new("RGBA", (target_w * ss, target_h * ss), (0, 0, 0, 0))
    bdraw = ImageDraw.Draw(border_hi)
    bdraw.rounded_rectangle(
        [(1, 1), (target_w * ss - 2, target_h * ss - 2)],
        radius=radius * ss,
        outline=(*t.chrome_border, 255),
        width=ss,
    )
    border = border_hi.resize((target_w, target_h), Image.Resampling.LANCZOS)
    canvas = Image.alpha_composite(canvas, border)

    dst_webp.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dst_webp, format="WEBP", quality=92, method=6)


def main() -> None:
    # Remove any stale v1 assets before writing v2
    for theme_name, theme in THEMES.items():
        out_dir = ASSETS_DIR / theme_name
        if out_dir.exists():
            for old in out_dir.glob("*"):
                old.unlink()
        out_dir.mkdir(parents=True, exist_ok=True)

        (out_dir / "header.svg").write_text(build_header_svg(theme), encoding="utf-8")
        (out_dir / "architecture.svg").write_text(build_architecture_svg(theme), encoding="utf-8")

        # Build crisp studio-framed live previews from verified live screenshots
        # Priority: Linta AI (1400x740 flagship) > ArkelOps (1400x630) > Karstayiz & Rota Igdir (820x460 equal pair)
        build_framed_preview(
            RAW_SITES_DIR / "linta.png",
            out_dir / "preview-linta.webp",
            domain="linta.ai",
            target_w=1400,
            target_h=730,
            t=theme,
            crop_box=(0.0, 0.0, 1.0, 0.88),
        )
        build_framed_preview(
            RAW_SITES_DIR / "arkelops.png",
            out_dir / "preview-arkelops.webp",
            domain="arkelops.com",
            target_w=1400,
            target_h=630,
            t=theme,
            crop_box=(0.0, 0.0, 1.0, 0.86),
        )
        build_framed_preview(
            RAW_SITES_DIR / "karstayiz_en.png",
            out_dir / "preview-karstayiz.webp",
            domain="karstayiz.org",
            target_w=820,
            target_h=430,
            t=theme,
            crop_box=(0.0, 0.14, 1.0, 0.96),
        )
        build_framed_preview(
            RAW_SITES_DIR / "rotaigdir_en.png",
            out_dir / "preview-rotaigdir.webp",
            domain="rotaigdir.com",
            target_w=820,
            target_h=430,
            t=theme,
            crop_box=(0.0, 0.0, 1.0, 0.92),
        )

    print("Generated v2 editorial assets (2 SVGs + 4 live previews per theme).")


if __name__ == "__main__":
    main()
