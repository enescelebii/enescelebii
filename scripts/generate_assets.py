#!/usr/bin/env python3
"""Deterministic SVG asset generator for enescelebii GitHub Profile README.

Generates paired dark and light GitHub-Primer-native SVGs under:
  assets/dark/*.svg
  assets/light/*.svg

Run:
  python scripts/generate_assets.py
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path
from typing import Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"


@dataclass(frozen=True)
class Theme:
    name: str
    canvas: str
    card_bg: str
    card_bg_bottom: str
    inner_bg: str
    border: str
    divider: str
    sheen: str
    dot_grid: str
    text_primary: str
    text_secondary: str
    text_muted: str
    tag_bg: str
    tag_border: str
    tag_text: str
    blue: str
    blue_bg: str
    blue_border: str
    green: str
    green_bg: str
    green_border: str
    amber: str
    amber_bg: str
    amber_border: str
    rail_line: str


THEMES: dict[str, Theme] = {
    "dark": Theme(
        name="dark",
        canvas="#0D1117",
        card_bg="#161B22",
        card_bg_bottom="#12171E",
        inner_bg="#0D1117",
        border="#30363D",
        divider="#21262D",
        sheen="#FFFFFF",
        dot_grid="#8B949E",
        text_primary="#F0F6FC",
        text_secondary="#9DA7B3",
        text_muted="#768390",
        tag_bg="#1F242C",
        tag_border="#30363D",
        tag_text="#C9D1D9",
        blue="#58A6FF",
        blue_bg="#121D2F",
        blue_border="#1F6FEB",
        green="#3FB950",
        green_bg="#10251A",
        green_border="#238636",
        amber="#D29922",
        amber_bg="#261F12",
        amber_border="#9E6A03",
        rail_line="#30363D",
    ),
    "light": Theme(
        name="light",
        canvas="#FFFFFF",
        card_bg="#FFFFFF",
        card_bg_bottom="#F6F8FA",
        inner_bg="#F6F8FA",
        border="#D0D7DE",
        divider="#E1E6EC",
        sheen="#FFFFFF",
        dot_grid="#6E7781",
        text_primary="#1F2328",
        text_secondary="#57606A",
        text_muted="#6E7781",
        tag_bg="#F3F5F7",
        tag_border="#D0D7DE",
        tag_text="#24292F",
        blue="#0969DA",
        blue_bg="#DDF4FF",
        blue_border="#54AEFF",
        green="#1A7F37",
        green_bg="#DAFBE1",
        green_border="#4AC26B",
        amber="#9A6700",
        amber_bg="#FFF8C5",
        amber_border="#D4A72C",
        rail_line="#D0D7DE",
    ),
}


def esc(text: str) -> str:
    return escape(text, quote=True)


def svg_wrap(width: int, height: int, body: str, extra_defs: str = "", style: str = "") -> str:
    style_block = f"<style>\n{style}\n</style>" if style else ""
    defs_block = f"<defs>\n{extra_defs}\n</defs>" if extra_defs else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none" role="img">\n'
        f"{style_block}\n"
        f"{defs_block}\n"
        f"{body}\n"
        f"</svg>\n"
    )


def card_surface_defs(t: Theme, grad_id: str = "cardBg") -> str:
    return (
        f'<linearGradient id="{grad_id}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{t.card_bg}"/>'
        f'<stop offset="100%" stop-color="{t.card_bg_bottom}"/>'
        f"</linearGradient>"
    )


def dot_pattern_defs(t: Theme, pat_id: str = "dotGrid") -> str:
    opacity = "0.18" if t.name == "dark" else "0.20"
    return (
        f'<pattern id="{pat_id}" width="18" height="18" patternUnits="userSpaceOnUse">'
        f'<circle cx="1.5" cy="1.5" r="1" fill="{t.dot_grid}" opacity="{opacity}"/>'
        f"</pattern>"
        f'<linearGradient id="{pat_id}Fade" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>'
        f'<stop offset="55%" stop-color="#FFFFFF" stop-opacity="0.25"/>'
        f'<stop offset="100%" stop-color="#FFFFFF" stop-opacity="1"/>'
        f"</linearGradient>"
        f'<mask id="{pat_id}Mask">'
        f'<rect width="100%" height="100%" fill="url(#{pat_id}Fade)"/>'
        f"</mask>"
    )


def card_shell(width: int, height: int, t: Theme, radius: int = 12, grad_id: str = "cardBg") -> str:
    sheen = (
        f'<line x1="{radius}" y1="1.5" x2="{width - radius}" y2="1.5" '
        f'stroke="{t.sheen}" stroke-opacity="0.06" stroke-width="1"/>'
        if t.name == "dark"
        else ""
    )
    return (
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="{radius}" '
        f'fill="url(#{grad_id})" stroke="{t.border}" stroke-width="1"/>'
        f"{sheen}"
    )


def render_pills(
    pills: Iterable[str],
    x_start: int,
    y: int,
    t: Theme,
    max_x: int,
    font_size: float = 10.5,
    height: int = 22,
    gap_x: int = 6,
    gap_y: int = 6,
) -> str:
    """Render clean hairline technical tags with automatic wrapping within max_x."""
    cx = float(x_start)
    cy = float(y)
    parts: list[str] = []
    char_w = font_size * 0.62
    for label in pills:
        w = max(36.0, round(len(label) * char_w + 16.0))
        if cx + w > max_x and cx > x_start:
            cx = float(x_start)
            cy += height + gap_y
        parts.append(
            f'<rect x="{cx:.0f}" y="{cy:.0f}" width="{w:.0f}" height="{height}" rx="5" '
            f'fill="{t.tag_bg}" stroke="{t.tag_border}" stroke-width="1"/>'
            f'<text x="{cx + w / 2:.1f}" y="{cy + height / 2 + 3.6:.1f}" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="{font_size}" font-weight="500" fill="{t.tag_text}">'
            f"{esc(label)}</text>"
        )
        cx += w + gap_x
    return "\n".join(parts)


def badge_pill(
    x_right: int,
    y: int,
    label: str,
    bg: str,
    border: str,
    text_color: str,
    dot_color: str | None = None,
    dot_class: str = "",
) -> str:
    """Right-aligned compact status badge."""
    pad_left = 20 if dot_color else 10
    w = round(len(label) * 6.45 + pad_left + 10)
    x = x_right - w
    dot_svg = ""
    if dot_color:
        cls = f' class="{dot_class}"' if dot_class else ""
        dot_svg = f'<circle cx="{x + 11}" cy="{y + 11}" r="3.2" fill="{dot_color}"{cls}/>'
    tx = x + pad_left
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="11" '
        f'fill="{bg}" stroke="{border}" stroke-width="1"/>'
        f"{dot_svg}"
        f'<text x="{tx}" y="{y + 14.5}" font-family="{FONT_MONO}" font-size="10.5" '
        f'font-weight="600" fill="{text_color}">{esc(label)}</text>'
    )


def icon_arrow_ne(x: int, y: int, color: str) -> str:
    return (
        f'<g transform="translate({x},{y})" stroke="{color}" stroke-width="1.5" '
        f'stroke-linecap="round" stroke-linejoin="round">'
        f'<path d="M3 11L11 3"/>'
        f'<path d="M5 3H11V9"/>'
        f"</g>"
    )


def icon_repo(x: int, y: int, color: str) -> str:
    return (
        f'<g transform="translate({x},{y})" stroke="{color}" stroke-width="1.35" '
        f'stroke-linecap="round" stroke-linejoin="round" fill="none">'
        f'<path d="M3 2.5A1.5 1.5 0 0 1 4.5 1H12v11H4.5A1.5 1.5 0 0 0 3 13.5V2.5Z"/>'
        f'<path d="M3 13.5A1.5 1.5 0 0 0 4.5 15H12v-3"/>'
        f'<path d="M6 4.5h3.5"/>'
        f"</g>"
    )


# ---------------------------------------------------------------------------
# 1. HERO BANNER (900 x 238)
# ---------------------------------------------------------------------------
def build_hero(t: Theme) -> str:
    w, h = 900, 238
    style = """
    @keyframes pulseRing {
      0%, 100% { opacity: 0.55; transform: scale(1); }
      50% { opacity: 0.08; transform: scale(2.1); }
    }
    .live-ring {
      transform-box: fill-box;
      transform-origin: center;
      animation: pulseRing 2.6s ease-in-out infinite;
    }
    @media (prefers-reduced-motion: reduce) {
      .live-ring { animation: none; opacity: 0.25; }
    }
    """
    defs = card_surface_defs(t) + "\n" + dot_pattern_defs(t, "heroDots")

    # Subtle layered infrastructure silhouette on the right (pure geometric lines, ultra-low noise)
    geo_stroke = t.border
    geo_accent = t.blue
    motif = f"""
    <g transform="translate(702, 34)" opacity="0.62">
      <rect x="0" y="0" width="172" height="28" rx="6" fill="{t.inner_bg}" stroke="{geo_stroke}" stroke-width="1"/>
      <circle cx="14" cy="14" r="3" fill="{t.green}"/>
      <text x="26" y="17.5" font-family="{FONT_MONO}" font-size="9.5" fill="{t.text_secondary}">api · orchestrator</text>

      <line x1="86" y1="28" x2="86" y2="44" stroke="{geo_stroke}" stroke-width="1" stroke-dasharray="2 2"/>

      <rect x="0" y="44" width="172" height="28" rx="6" fill="{t.inner_bg}" stroke="{geo_accent}" stroke-opacity="0.55" stroke-width="1"/>
      <circle cx="14" cy="58" r="3" fill="{geo_accent}"/>
      <text x="26" y="61.5" font-family="{FONT_MONO}" font-size="9.5" fill="{t.text_secondary}">guardrails · vllm</text>

      <line x1="86" y1="72" x2="86" y2="88" stroke="{geo_stroke}" stroke-width="1" stroke-dasharray="2 2"/>

      <rect x="0" y="88" width="172" height="28" rx="6" fill="{t.inner_bg}" stroke="{geo_stroke}" stroke-width="1"/>
      <circle cx="14" cy="102" r="3" fill="{t.amber}"/>
      <text x="26" y="105.5" font-family="{FONT_MONO}" font-size="9.5" fill="{t.text_secondary}">k8s · devsecops ci</text>
    </g>
    """

    # Bottom metrics strip (4 equal columns across 852px -> 213px each)
    metrics = [
        ("CURRENT ROLE", "Arch & DevOps Lead · TECHNATOLIA"),
        ("PRODUCTION", "4 Live Systems Shipped"),
        ("CORE STACK", ".NET 10 · Java/Spring · Python"),
        ("DELIVERY", "Docker · Kubernetes · DevSecOps"),
    ]
    metric_parts = [f'<line x1="24" y1="176" x2="{w - 24}" y2="176" stroke="{t.divider}" stroke-width="1"/>']
    col_w = 213
    for idx, (label, val) in enumerate(metrics):
        x = 24 + idx * col_w
        if idx > 0:
            metric_parts.append(
                f'<line x1="{x - 10}" y1="188" x2="{x - 10}" y2="220" stroke="{t.divider}" stroke-width="1"/>'
            )
        metric_parts.append(
            f'<text x="{x}" y="197" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" '
            f'letter-spacing="0.8" fill="{t.text_muted}">{esc(label)}</text>'
            f'<text x="{x}" y="216" font-family="{FONT_SANS}" font-size="12" font-weight="600" '
            f'fill="{t.text_primary}">{esc(val)}</text>'
        )

    body = f"""
    {card_shell(w, h, t, radius=12)}
    <rect x="1" y="1" width="{w - 2}" height="174" rx="11" fill="url(#heroDots)" mask="url(#heroDotsMask)"/>
    {motif}

    <!-- Status pill -->
    <rect x="24" y="22" width="234" height="24" rx="12" fill="{t.green_bg}" stroke="{t.green_border}" stroke-width="1"/>
    <circle cx="38" cy="34" r="3.5" fill="{t.green}" class="live-ring"/>
    <circle cx="38" cy="34" r="3.5" fill="{t.green}"/>
    <text x="50" y="37.5" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" fill="{t.green}">OPEN TO BACKEND &amp; DEVOPS ROLES</text>

    <text x="272" y="37.5" font-family="{FONT_MONO}" font-size="10.5" fill="{t.text_muted}">Istanbul, TR · B.Sc. Computer Engineering</text>

    <!-- Main Lockup -->
    <text x="24" y="86" font-family="{FONT_SANS}" font-size="33" font-weight="700" letter-spacing="-0.6" fill="{t.text_primary}">Enes Çelebi</text>
    <text x="24" y="112" font-family="{FONT_SANS}" font-size="15" font-weight="600" fill="{t.blue}">Backend &amp; DevOps Engineer<tspan dx="8" font-size="14" font-weight="400" fill="{t.text_secondary}">·  Distributed Systems &amp; Cloud-Native Infrastructure</tspan></text>

    <text x="24" y="138" font-family="{FONT_SANS}" font-size="12.8" fill="{t.text_secondary}">Architecting independently scalable microservices, defense-in-depth AI</text>
    <text x="24" y="157" font-family="{FONT_SANS}" font-size="12.8" fill="{t.text_secondary}">infrastructure, and automated DevSecOps pipelines running in production.</text>

    {"".join(metric_parts)}
    """
    return svg_wrap(w, h, body, extra_defs=defs, style=style)


# ---------------------------------------------------------------------------
# 2. ARCHITECTURE & DEVSECOPS FLOW (900 x 322, subtle animated signal flow)
# ---------------------------------------------------------------------------
def build_architecture(t: Theme) -> str:
    w, h = 900, 322
    style = """
    @keyframes flowDash {
      from { stroke-dashoffset: 24; }
      to { stroke-dashoffset: 0; }
    }
    .flow-blue {
      stroke-dasharray: 4 4;
      animation: flowDash 1.4s linear infinite;
    }
    .flow-green {
      stroke-dasharray: 4 4;
      animation: flowDash 1.8s linear infinite;
    }
    @media (prefers-reduced-motion: reduce) {
      .flow-blue, .flow-green { animation: none; stroke-dasharray: none; }
    }
    """
    defs = (
        card_surface_defs(t)
        + "\n"
        + dot_pattern_defs(t, "archDots")
        + f'\n<marker id="arrBlue" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M1 1.5L7 4L1 6.5" fill="none" stroke="{t.blue}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></marker>'
        + f'\n<marker id="arrGreen" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M1 1.5L7 4L1 6.5" fill="none" stroke="{t.green}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></marker>'
    )

    runtime_nodes = [
        ("CLIENTS", "Web · Mobile", "Desktop Agent", t.border, t.text_muted),
        ("EDGE & AUTH", "Keycloak OIDC", "Redis Rate Limit", t.border, t.blue),
        ("CORE & ORCH", ".NET 10 LTS API", "MCP · SSE Stream", t.blue_border, t.blue),
        ("GUARDRAILS", "Prompt Guard 2", "<15ms · Token Fence", t.amber_border, t.amber),
        ("AI & RAG", "Multi-GPU vLLM", "Qdrant + BM25", t.blue_border, t.blue),
    ]

    pipeline_nodes = [
        ("01 FILTER", "paths-filter", "Monorepo Matrix", t.border, t.text_muted),
        ("02 VERIFY", "Testcontainers", "Isolated Postgres", t.border, t.green),
        ("03 SECURE", "Semgrep · Trivy", "Gitleaks Gates", t.amber_border, t.amber),
        ("04 PACKAGE", "Multi-Stage Docker", "GHCR SemVer", t.border, t.green),
        ("05 DEPLOY", "Self-Hosted CI", "Linux Production", t.green_border, t.green),
    ]

    def draw_band(
        nodes: list[tuple[str, str, str, str, str]],
        y_top: int,
        flow_color: str,
        flow_cls: str,
        marker_id: str,
    ) -> str:
        node_w = 148
        node_h = 68
        gap = 28
        start_x = 24
        out: list[str] = []
        for idx, (tag, line1, line2, border_c, accent_c) in enumerate(nodes):
            x = start_x + idx * (node_w + gap)
            out.append(
                f'<rect x="{x}" y="{y_top}" width="{node_w}" height="{node_h}" rx="8" '
                f'fill="{t.inner_bg}" stroke="{border_c}" stroke-width="1.2"/>'
                f'<circle cx="{x + 13}" cy="{y_top + 16}" r="2.8" fill="{accent_c}"/>'
                f'<text x="{x + 22}" y="{y_top + 19.5}" font-family="{FONT_MONO}" font-size="9.2" '
                f'font-weight="600" letter-spacing="0.5" fill="{accent_c}">{esc(tag)}</text>'
                f'<text x="{x + 12}" y="{y_top + 39}" font-family="{FONT_SANS}" font-size="12" '
                f'font-weight="600" fill="{t.text_primary}">{esc(line1)}</text>'
                f'<text x="{x + 12}" y="{y_top + 56}" font-family="{FONT_MONO}" font-size="10.2" '
                f'fill="{t.text_secondary}">{esc(line2)}</text>'
            )
            if idx < len(nodes) - 1:
                x1 = x + node_w + 2
                x2 = x + node_w + gap - 3
                ym = y_top + node_h / 2
                out.append(
                    f'<line x1="{x1}" y1="{ym:.1f}" x2="{x2}" y2="{ym:.1f}" '
                    f'stroke="{flow_color}" stroke-width="1.6" class="{flow_cls}" '
                    f'marker-end="url(#{marker_id})"/>'
                )
        return "\n".join(out)

    body = f"""
    {card_shell(w, h, t, radius=12)}
    <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="11" fill="url(#archDots)" mask="url(#archDotsMask)"/>

    <!-- Header bar -->
    <text x="24" y="29" font-family="{FONT_MONO}" font-size="10.8" font-weight="600" letter-spacing="0.8" fill="{t.text_primary}">PRODUCTION ARCHITECTURE · RUNTIME &amp; DEVSECOPS FLOW</text>

    <!-- Legend -->
    <circle cx="578" cy="25" r="3" fill="{t.blue}"/>
    <text x="586" y="28.5" font-family="{FONT_MONO}" font-size="9.8" fill="{t.text_muted}">Request Flow</text>
    <circle cx="678" cy="25" r="3" fill="{t.amber}"/>
    <text x="686" y="28.5" font-family="{FONT_MONO}" font-size="9.8" fill="{t.text_muted}">Security Gate</text>
    <circle cx="786" cy="25" r="3" fill="{t.green}"/>
    <text x="794" y="28.5" font-family="{FONT_MONO}" font-size="9.8" fill="{t.text_muted}">CI/CD Delivery</text>

    <line x1="24" y1="42" x2="{w - 24}" y2="42" stroke="{t.divider}" stroke-width="1"/>

    <!-- Band 1 Label -->
    <text x="24" y="62" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.6" fill="{t.blue}">DISTRIBUTED AI RUNTIME (LINTA AI + DESKTOP AGENT)</text>
    {draw_band(runtime_nodes, 72, t.blue, "flow-blue", "arrBlue")}
    <text x="24" y="160" font-family="{FONT_MONO}" font-size="10.2" fill="{t.text_muted}">Endpoint zero-trust approval cards  ·  Spotlighting nonce RAG isolation  ·  Sliding-window post-inference streaming guard</text>

    <line x1="24" y1="176" x2="{w - 24}" y2="176" stroke="{t.divider}" stroke-width="1"/>

    <!-- Band 2 Label -->
    <text x="24" y="198" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.6" fill="{t.green}">AUTOMATED DEVSECOPS DELIVERY PIPELINE (GITHUB ACTIONS)</text>
    {draw_band(pipeline_nodes, 208, t.green, "flow-green", "arrGreen")}
    <text x="24" y="297" font-family="{FONT_MONO}" font-size="10.2" fill="{t.text_muted}">Parallel self-hosted Linux runners  ·  Zero-secret scanning &amp; SBOM/CVE checks  ·  Semantic release container gating</text>
    """
    return svg_wrap(w, h, body, extra_defs=defs, style=style)


# ---------------------------------------------------------------------------
# 3. PRODUCTION SYSTEMS @ TECHNATOLIA (Priority: Linta AI > ArkelOps > Karstayiz = Rota Igdir)
# ---------------------------------------------------------------------------
def build_prod_linta(t: Theme) -> str:
    w, h = 900, 244
    defs = card_surface_defs(t)
    pills = render_pills(
        [
            ".NET 10 LTS",
            "FastAPI",
            "Multi-GPU vLLM",
            "Qdrant + BM25",
            "MCP",
            "Avalonia",
            "Prompt Guard 2",
            "Keycloak OIDC",
            "Redis",
            "DevSecOps",
        ],
        x_start=26,
        y=204,
        t=t,
        max_x=w - 22,
        font_size=10.0,
    )
    body = f"""
    {card_shell(w, h, t, radius=12)}
    <rect x="0.5" y="12" width="3.5" height="{h - 24}" rx="1.75" fill="{t.blue}"/>

    <!-- Top meta -->
    <text x="26" y="30" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.8" fill="{t.blue}">01 · FLAGSHIP PRODUCTION SYSTEM · TECHNATOLIA</text>
    {badge_pill(w - 24, 15, "LIVE · linta.ai ↗", t.green_bg, t.green_border, t.green, dot_color=t.green)}

    <!-- Title -->
    <text x="26" y="60" font-family="{FONT_SANS}" font-size="21" font-weight="700" fill="{t.text_primary}">Linta AI<tspan dx="10" font-size="13.8" font-weight="500" fill="{t.text_secondary}">—  Enterprise Distributed AI, Cybersecurity Platform &amp; Desktop Agent</tspan></text>

    <!-- Two cohesive sub-panels: Cloud Platform + Desktop Agent (same project) -->
    <rect x="26" y="76" width="416" height="114" rx="8" fill="{t.inner_bg}" stroke="{t.divider}" stroke-width="1"/>
    <text x="40" y="96" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.6" fill="{t.blue}">CLOUD PLATFORM &amp; AI ORCHESTRATION</text>
    <text x="40" y="117" font-family="{FONT_SANS}" font-size="12.2" fill="{t.text_secondary}">Independently scalable monorepo: .NET 10 Web API &amp; AI</text>
    <text x="40" y="135" font-family="{FONT_SANS}" font-size="12.2" fill="{t.text_secondary}">Orchestrator, Multi-GPU vLLM router, Python FastAPI Hybrid</text>
    <text x="40" y="153" font-family="{FONT_SANS}" font-size="12.2" fill="{t.text_secondary}">RAG (Qdrant + BM25), MCP host, and 3-layer LLM guardrails</text>
    <text x="40" y="171" font-family="{FONT_SANS}" font-size="12.2" fill="{t.text_secondary}">(CPU Prompt Guard 2 &lt;15ms + Streaming Token Guard).</text>

    <rect x="458" y="76" width="418" height="114" rx="8" fill="{t.inner_bg}" stroke="{t.divider}" stroke-width="1"/>
    <text x="472" y="96" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.6" fill="{t.amber}">LINTA DESKTOP · ENDPOINT INCIDENT AGENT</text>
    <text x="472" y="117" font-family="{FONT_SANS}" font-size="12.2" fill="{t.text_secondary}">Cross-platform client (.NET 10, Avalonia) for Windows,</text>
    <text x="472" y="135" font-family="{FONT_SANS}" font-size="12.2" fill="{t.text_secondary}">Linux &amp; macOS executing 19 local security triage and</text>
    <text x="472" y="153" font-family="{FONT_SANS}" font-size="12.2" fill="{t.text_secondary}">remediation tools over SSE chat streams with explicit</text>
    <text x="472" y="171" font-family="{FONT_SANS}" font-size="12.2" fill="{t.text_secondary}">per-action user approval and encrypted quarantine.</text>

    {pills}
    """
    return svg_wrap(w, h, body, extra_defs=defs)


def build_prod_arkelops(t: Theme) -> str:
    w, h = 900, 174
    defs = card_surface_defs(t)
    pills = render_pills(
        [
            ".NET 8",
            "ASP.NET Core",
            "CQRS / MediatR",
            "PostgreSQL",
            "EF Core",
            "Hierarchical RBAC",
            "QR Field Ops",
            "Docker Compose",
            "Nginx",
        ],
        x_start=26,
        y=136,
        t=t,
        max_x=w - 24,
        font_size=10.2,
    )
    body = f"""
    {card_shell(w, h, t, radius=12)}
    <rect x="0.5" y="12" width="3.5" height="{h - 24}" rx="1.75" fill="{t.green}"/>

    <text x="26" y="30" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.8" fill="{t.green}">02 · PRODUCTION PLATFORM · TECHNATOLIA</text>
    {badge_pill(w - 24, 15, "LIVE · arkelops.com ↗", t.green_bg, t.green_border, t.green, dot_color=t.green)}

    <text x="26" y="59" font-family="{FONT_SANS}" font-size="19.5" font-weight="700" fill="{t.text_primary}">ArkelOps (AYS)<tspan dx="10" font-size="13.8" font-weight="500" fill="{t.text_secondary}">—  Enterprise Zero Waste Management &amp; Field Operations Platform</tspan></text>

    <text x="26" y="88" font-family="{FONT_SANS}" font-size="12.8" fill="{t.text_secondary}">Modular .NET 8 / ASP.NET Core backend engineered with CQRS, PostgreSQL &amp; EF Core serving web admin and mobile field apps.</text>
    <text x="26" y="109" font-family="{FONT_SANS}" font-size="12.8" fill="{t.text_secondary}">Built hierarchical RBAC (organization → campus → zone → waste point) via JWT claims, QR tracking workflows, and Linux/Nginx prod ops.</text>

    {pills}
    """
    return svg_wrap(w, h, body, extra_defs=defs)


def build_prod_cityportal(
    t: Theme,
    title: str,
    domain: str,
    lines: list[str],
    tags: list[str],
) -> str:
    w, h = 442, 182
    defs = card_surface_defs(t)
    pills = render_pills(tags, x_start=20, y=144, t=t, max_x=w - 18, font_size=10.0)
    desc_svg = "\n".join(
        f'<text x="20" y="{88 + i * 18}" font-family="{FONT_SANS}" font-size="12.3" fill="{t.text_secondary}">{esc(line)}</text>'
        for i, line in enumerate(lines)
    )
    body = f"""
    {card_shell(w, h, t, radius=12)}
    <text x="20" y="28" font-family="{FONT_MONO}" font-size="9.8" font-weight="600" letter-spacing="0.7" fill="{t.text_muted}">03 · CITYPORTAL LIVE DEPLOYMENT</text>
    {badge_pill(w - 18, 13, f"LIVE · {domain} ↗", t.green_bg, t.green_border, t.green, dot_color=t.green)}

    <text x="20" y="58" font-family="{FONT_SANS}" font-size="18.5" font-weight="700" fill="{t.text_primary}">{esc(title)}</text>
    {desc_svg}
    {pills}
    """
    return svg_wrap(w, h, body, extra_defs=defs)


# ---------------------------------------------------------------------------
# 4. EXPERIENCE TIMELINE CARDS (900 x 122..130, clickable per company)
# ---------------------------------------------------------------------------
def build_experience_card(
    t: Theme,
    company: str,
    role: str,
    period_loc: str,
    bullets: list[str],
    tags: list[str],
    is_current: bool = False,
    rail_top: bool = True,
    rail_bottom: bool = True,
) -> str:
    w, h = 900, 146
    defs = card_surface_defs(t)
    rx = 26
    cy = 34
    rail_parts: list[str] = []
    if rail_top:
        rail_parts.append(f'<line x1="{rx}" y1="0" x2="{rx}" y2="{cy - 7}" stroke="{t.rail_line}" stroke-width="1.5"/>')
    if rail_bottom:
        rail_parts.append(f'<line x1="{rx}" y1="{cy + 7}" x2="{rx}" y2="{h}" stroke="{t.rail_line}" stroke-width="1.5"/>')
    if is_current:
        rail_parts.append(f'<circle cx="{rx}" cy="{cy}" r="6.5" fill="{t.green_bg}" stroke="{t.green}" stroke-width="1.5"/>')
        rail_parts.append(f'<circle cx="{rx}" cy="{cy}" r="2.8" fill="{t.green}"/>')
    else:
        rail_parts.append(f'<circle cx="{rx}" cy="{cy}" r="5.5" fill="{t.card_bg}" stroke="{t.text_muted}" stroke-width="1.5"/>')

    bullet_svg = "\n".join(
        f'<circle cx="52" cy="{62 + i * 20}" r="2" fill="{t.text_muted}"/>'
        f'<text x="62" y="{66 + i * 20}" font-family="{FONT_SANS}" font-size="12.5" fill="{t.text_secondary}">{esc(b)}</text>'
        for i, b in enumerate(bullets)
    )
    pills = render_pills(tags, x_start=48, y=106, t=t, max_x=w - 24, font_size=10.0)
    period_color = t.green if is_current else t.text_muted

    body = f"""
    {card_shell(w, h, t, radius=11)}
    {"".join(rail_parts)}

    <text x="48" y="38" font-family="{FONT_SANS}" font-size="16" font-weight="700" fill="{t.text_primary}">{esc(company)}<tspan dx="10" font-size="13.5" font-weight="500" fill="{t.blue if is_current else t.text_secondary}">·  {esc(role)}</tspan></text>

    <text x="{w - 38}" y="37" text-anchor="end" font-family="{FONT_MONO}" font-size="10.8" font-weight="600" fill="{period_color}">{esc(period_loc)}</text>
    {icon_arrow_ne(w - 32, 26, t.text_muted)}

    {bullet_svg}
    {pills}
    """
    return svg_wrap(w, h, body, extra_defs=defs)


# ---------------------------------------------------------------------------
# 5. OPEN-SOURCE REPO CARDS (442 x 154)
# ---------------------------------------------------------------------------
def build_oss_card(
    t: Theme,
    title: str,
    repo_slug: str,
    lines: list[str],
    tags: list[str],
) -> str:
    w, h = 442, 154
    defs = card_surface_defs(t)
    pills = render_pills(tags, x_start=20, y=116, t=t, max_x=w - 18, font_size=9.8)
    desc_svg = "\n".join(
        f'<text x="20" y="{77 + i * 17}" font-family="{FONT_SANS}" font-size="12.2" fill="{t.text_secondary}">{esc(line)}</text>'
        for i, line in enumerate(lines)
    )
    body = f"""
    {card_shell(w, h, t, radius=11)}
    {icon_repo(20, 20, t.text_muted)}
    <text x="40" y="32" font-family="{FONT_SANS}" font-size="14.5" font-weight="700" fill="{t.text_primary}">{esc(title)}</text>
    {icon_arrow_ne(w - 30, 19, t.text_muted)}

    <text x="20" y="51" font-family="{FONT_MONO}" font-size="10.2" fill="{t.blue}">{esc(repo_slug)}</text>
    {desc_svg}
    {pills}
    """
    return svg_wrap(w, h, body, extra_defs=defs)


# ---------------------------------------------------------------------------
# 6. ENGINEERING STACK MATRIX (900 x 214)
# ---------------------------------------------------------------------------
def build_stack(t: Theme) -> str:
    w, h = 900, 214
    defs = card_surface_defs(t)
    columns = [
        (
            "BACKEND & ARCH",
            t.blue,
            [
                "Java · Spring Boot / Cloud",
                "C# · .NET 8 / 9 / 10 LTS",
                "Python · FastAPI",
                "CQRS · MediatR · DDD",
                "Vertical Slice · REST · SSE",
            ],
        ),
        (
            "DISTRIBUTED & AI",
            t.blue,
            [
                "Apache Kafka · KRaft",
                "Redis · DragonflyDB Pub/Sub",
                "API Gateway · Eureka",
                "MCP · Multi-GPU vLLM",
                "Qdrant Vector DB · BM25",
            ],
        ),
        (
            "DEVOPS & CLOUD",
            t.green,
            [
                "Docker · Multi-Stage Builds",
                "Kubernetes · Linux Ops",
                "GitHub Actions · GitLab CI",
                "Nginx · GHCR · Oracle VPS",
                "Semgrep · Trivy · Gitleaks",
            ],
        ),
        (
            "DATA, SEC & OBS",
            t.amber,
            [
                "PostgreSQL · MongoDB · MySQL",
                "Keycloak OIDC/PKCE · RBAC",
                "RSA JWT · LLM Guardrails",
                "Prometheus · Grafana · Zipkin",
                "OpenTelemetry · Testcontainers",
            ],
        ),
    ]

    col_w = 213
    parts: list[str] = [
        card_shell(w, h, t, radius=12),
        f'<text x="24" y="29" font-family="{FONT_MONO}" font-size="10.8" font-weight="600" letter-spacing="0.8" fill="{t.text_primary}">TECHNICAL STACK &amp; PRODUCTION TOOLING</text>',
        f'<line x1="24" y1="42" x2="{w - 24}" y2="42" stroke="{t.divider}" stroke-width="1"/>',
    ]

    for idx, (heading, accent, items) in enumerate(columns):
        x = 24 + idx * col_w
        if idx > 0:
            parts.append(f'<line x1="{x - 10}" y1="54" x2="{x - 10}" y2="{h - 18}" stroke="{t.divider}" stroke-width="1"/>')
        parts.append(
            f'<circle cx="{x + 4}" cy="64" r="3" fill="{accent}"/>'
            f'<text x="{x + 13}" y="67.5" font-family="{FONT_MONO}" font-size="10" font-weight="600" '
            f'letter-spacing="0.6" fill="{accent}">{esc(heading)}</text>'
        )
        for row, item in enumerate(items):
            parts.append(
                f'<text x="{x}" y="{94 + row * 24}" font-family="{FONT_SANS}" font-size="12.2" '
                f'fill="{t.text_secondary}">{esc(item)}</text>'
            )

    return svg_wrap(w, h, "\n".join(parts), extra_defs=defs)


# ---------------------------------------------------------------------------
# 7. FOOTER CREDENTIALS STRIP (900 x 72)
# ---------------------------------------------------------------------------
def build_footer(t: Theme) -> str:
    w, h = 900, 72
    defs = card_surface_defs(t)
    body = f"""
    {card_shell(w, h, t, radius=11)}
    <text x="24" y="29" font-family="{FONT_MONO}" font-size="9.6" font-weight="600" letter-spacing="0.8" fill="{t.text_muted}">EDUCATION</text>
    <text x="24" y="49" font-family="{FONT_SANS}" font-size="12.8" font-weight="600" fill="{t.text_primary}">B.Sc. Computer Engineering · Karabük University (2021–2026) · GPA 3.17 / 4.00</text>

    <line x1="538" y1="16" x2="538" y2="56" stroke="{t.divider}" stroke-width="1"/>

    <text x="556" y="29" font-family="{FONT_MONO}" font-size="9.6" font-weight="600" letter-spacing="0.8" fill="{t.text_muted}">CURRENT FOCUS</text>
    <text x="556" y="49" font-family="{FONT_SANS}" font-size="12.8" font-weight="600" fill="{t.blue}">CKA (Kubernetes Admin) · Go Cloud-Native Tooling</text>
    """
    return svg_wrap(w, h, body, extra_defs=defs)


def generate_all() -> None:
    for theme_name, theme in THEMES.items():
        out_dir = ASSETS_DIR / theme_name
        out_dir.mkdir(parents=True, exist_ok=True)

        svgs: dict[str, str] = {
            "hero.svg": build_hero(theme),
            "architecture.svg": build_architecture(theme),
            "prod-linta.svg": build_prod_linta(theme),
            "prod-arkelops.svg": build_prod_arkelops(theme),
            "prod-karstayiz.svg": build_prod_cityportal(
                theme,
                title="Karstayiz",
                domain="karstayiz.org",
                lines=[
                    "Live white-label city discovery platform for Kars built",
                    "on our isolated CityPortal engine — .NET 9 Vertical Slice,",
                    "Next.js 15 App Router, on-prem Docker & ImageSharp/WebP.",
                ],
                tags=[".NET 9", "Vertical Slice", "Next.js 15", "PostgreSQL", "Docker"],
            ),
            "prod-rotaigdir.svg": build_prod_cityportal(
                theme,
                title="Rota Iğdır",
                domain="rotaigdir.com",
                lines=[
                    "Live white-label city promotion & route planning portal",
                    "for Iğdır powered by CityPortal — dynamic CMS pages,",
                    "self-hosted WebP media pipeline & zero external storage.",
                ],
                tags=[".NET 9", "Next.js 15", "ImageSharp/WebP", "Nginx", "On-Prem"],
            ),
            "exp-technatolia.svg": build_experience_card(
                theme,
                company="TECHNATOLIA",
                role="Backend Developer — Architecture & DevOps Lead",
                period_loc="Feb 2026 – Present · Istanbul, TR",
                bullets=[
                    "Architected Linta AI distributed monorepo (.NET 10, FastAPI, Multi-GPU vLLM, Desktop Agent) & GitHub Actions DevSecOps.",
                    "Delivered & operate ArkelOps (AYS) zero-waste backend (.NET 8, CQRS, hierarchical RBAC) and CityPortal live deployments.",
                ],
                tags=[".NET 8/9/10", "Python FastAPI", "Docker", "GitHub Actions", "Keycloak", "PostgreSQL", "Redis"],
                is_current=True,
                rail_top=False,
                rail_bottom=True,
            ),
            "exp-dpointgroup.svg": build_experience_card(
                theme,
                company="DpointGroup",
                role="Backend Developer Intern",
                period_loc="Jul 2025 – Sep 2025 · Barcelona, ES",
                bullets=[
                    "Developed Python backend services for real-time price comparison, market intelligence, and automated marketplace updates.",
                    "Integrated external data feeds and improved extraction pipelines powering business analysis and franchise evaluation.",
                ],
                tags=["Python", "Data Pipelines", "Backend Services", "Market Intelligence", "Automation"],
                is_current=False,
                rail_top=True,
                rail_bottom=True,
            ),
            "exp-ozguryazilim.svg": build_experience_card(
                theme,
                company="Özgür Yazılım A.Ş.",
                role="Software Engineering Intern · Tekir Talent Management (OSS)",
                period_loc="Jul 2024 – Sep 2024 · Türkiye",
                bullets=[
                    "Contributed production features across 7 enterprise HR modules (Java, Spring Boot, Telve, MongoDB) & ValueStore migration.",
                    "Authored Karate & JUnit integration tests; resolved GitLab CI/CD, Jenkins, LDAP health-check & cross-module pipeline bugs.",
                ],
                tags=["Java", "Spring Boot", "MongoDB", "Karate", "JUnit", "GitLab CI/CD", "Jenkins"],
                is_current=False,
                rail_top=True,
                rail_bottom=False,
            ),
            "oss-banking-saga.svg": build_oss_card(
                theme,
                title="Banking System — Saga & Fraud Engine",
                repo_slug="Banking-System-SagaPattern-With-FraudService",
                lines=[
                    "Event-driven banking microservices with Saga orchestration,",
                    "compensating transactions & real-time fraud detection.",
                ],
                tags=["Java", "Spring Boot", "Kafka", "Redis", "Docker"],
            ),
            "oss-home-energy.svg": build_oss_card(
                theme,
                title="Home Energy Telemetry Microservices",
                repo_slug="Home-Energy-Tracker-with-MicroServices",
                lines=[
                    "6-service telemetry ingestion pipeline with Kafka KRaft,",
                    "real-time threshold alerting & Spring AI (Ollama) insights.",
                ],
                tags=["Java 21", "Spring AI", "Kafka KRaft", "Docker"],
            ),
            "oss-kafka-lab.svg": build_oss_card(
                theme,
                title="Kafka High-Throughput Benchmark Lab",
                repo_slug="kafka-high-throughput-lab",
                lines=[
                    "Local benchmark harness measuring producer throughput,",
                    "partition parallelism, consumer lag & Prometheus metrics.",
                ],
                tags=["Java", "Apache Kafka", "Prometheus", "Benchmarks"],
            ),
            "oss-k8s-microservices.svg": build_oss_card(
                theme,
                title="Cloud-Native K8s Microservices",
                repo_slug="Microservices-with-Kubernetes-and-Angular",
                lines=[
                    "Kubernetes-deployed microservices with API Gateway,",
                    "Keycloak OIDC, Kafka & OTel / Grafana / Tempo / Loki.",
                ],
                tags=["Spring Cloud", "Kubernetes", "Keycloak", "OpenTelemetry"],
            ),
            "oss-rsa-jwt.svg": build_oss_card(
                theme,
                title="Asymmetric RSA JWT & VPS CI/CD",
                repo_slug="Spring-Security-JWT-Asymmetric-Encryption",
                lines=[
                    "RSA public/private key JWT auth with runtime key mounting,",
                    "GitHub Actions Docker deploy & Oracle Cloud VPS hosting.",
                ],
                tags=["Spring Security 6", "RSA JWT", "GitHub Actions", "Oracle VPS"],
            ),
            "oss-ecommerce.svg": build_oss_card(
                theme,
                title="E-Commerce Microservices Platform",
                repo_slug="microservice-e-commerce-app",
                lines=[
                    "DDD bounded contexts with Gateway, Eureka, Config Server,",
                    "Keycloak realm import, Kafka & Zipkin distributed tracing.",
                ],
                tags=["Spring Cloud", "PostgreSQL", "MongoDB", "Zipkin"],
            ),
            "stack.svg": build_stack(theme),
            "footer.svg": build_footer(theme),
        }

        for filename, content in svgs.items():
            (out_dir / filename).write_text(content, encoding="utf-8")

    print(f"Generated {len(svgs)} SVGs for dark and light themes under {ASSETS_DIR}")


if __name__ == "__main__":
    generate_all()
