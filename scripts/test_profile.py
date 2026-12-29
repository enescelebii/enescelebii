"""Validation suite for enescelebii GitHub Profile README (animated portfolio)."""

from pathlib import Path
import re
import xml.etree.ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"
ASSETS_DIR = REPO_ROOT / "assets"

ANIMATED = ["hero-motion.svg", "runtime-motion.svg"]
THEMES = ("dark", "light", "dark-mobile", "light-mobile")
SECTIONS = [
    "hero-motion", "runtime-motion", "linta", "arkel", "kars", "igdir", "tech", "dpoint",
    "ozgur", "stack", *(f"title{i}" for i in range(1, 6)),
    *(f"repo{i}" for i in range(6)),
]

REQUIRED_LINKS = [
    "https://www.linkedin.com/in/enescelebi1/",
    "mailto:enescelebi222@gmail.com",
    "https://technatolia.com/",
    "https://linta.ai/",
    "https://arkelops.com/",
    "https://karstayiz.org/",
    "https://rotaigdir.com/",
    "https://dpointgroup.com/",
    "https://www.ozguryazilim.com.tr/urun/tekir-yetenek-yonetim-sistemi/",
    "https://github.com/enescelebii/Banking-System-SagaPattern-With-FraudService",
    "https://github.com/enescelebii/Home-Energy-Tracker-with-MicroServices",
    "https://github.com/enescelebii/kafka-high-throughput-lab",
    "https://github.com/enescelebii/Microservices-with-Kubernetes-and-Angular",
    "https://github.com/enescelebii/Spring-Security-JWT-Asymmetric-Encryption",
    "https://github.com/enescelebii/microservice-e-commerce-app",
]

FORBIDDEN_PATTERNS = [
    "github.com/TECHNATOLIA/",
    "github.com/ozguryazilim/tekir",
    "github-readme-stats",
    "streak-stats",
    "readme-typing-svg",
    "skillicons.dev",
]


def test_assets_exist_and_valid() -> None:
    for theme in THEMES:
        for svg_name in ANIMATED:
            p = ASSETS_DIR / ("cards-" + theme) / svg_name
            assert p.exists(), f"Missing SVG: {p}"
            raw = p.read_text(encoding="utf-8")
            root = ET.fromstring(raw)
            assert root.tag.endswith("svg"), f"Invalid SVG root: {p}"
            assert "viewBox" in root.attrib, f"Missing viewBox: {p}"
            assert "prefers-reduced-motion: reduce" in raw, f"Missing reduced-motion: {p}"

            assert "@keyframes" in raw and "<script" not in raw
        for name in [*SECTIONS, "hero-still", "runtime-still"]:
            p = ASSETS_DIR / ("cards-" + theme) / f"{name}.svg"
            raw = p.read_text(encoding="utf-8")
            root = ET.fromstring(raw)
            if not theme.endswith("-mobile"):
                sizes = {"hero-motion": (900, 238), "runtime-motion": (900, 322),
                         "linta": (900, 251), "arkel": (900, 181),
                         "kars": (442, 182), "igdir": (442, 182)}
                if name in sizes:
                    assert tuple(map(int, root.attrib["viewBox"].split()[2:])) == sizes[name]
            if not theme.endswith("-mobile"):
                sizes = {"hero-motion": (900, 238), "runtime-motion": (900, 322),
                         "linta": (900, 251), "arkel": (900, 181),
                         "kars": (442, 182), "igdir": (442, 182)}
                if name in sizes:
                    assert tuple(map(int, root.attrib["viewBox"].split()[2:])) == sizes[name]
            if not theme.endswith("-mobile"):
                sizes = {"hero-motion": (900, 238), "runtime-motion": (900, 322),
                         "linta": (900, 251), "arkel": (900, 181),
                         "kars": (442, 182), "igdir": (442, 182)}
                if name in sizes:
                    assert tuple(map(int, root.attrib["viewBox"].split()[2:])) == sizes[name]
            assert root.findall(".//{*}text"), f"Missing vector text in {p}"
            assert "<script" not in raw and "data:image/png" not in raw
            if name in ("kars", "igdir"):
                assert raw.count("data:image/webp") == 1
            else:
                assert not root.findall(".//{*}image"), f"Raster artwork in {p}"
            if name.endswith("-still"):
                assert "@keyframes" not in raw


def test_readme_references_and_links() -> None:
    content = README_PATH.read_text(encoding="utf-8")
    refs = re.findall(r'(?:src|srcset)="([^"]+)"', content)
    assert len(set(refs)) == len(THEMES) * (len(ANIMATED) + len(SECTIONS))
    assert content.count("<picture>") == len(SECTIONS)
    still_sources = re.findall(r'<source media="([^"]+)" srcset="[^"]+-still.svg"', content)
    assert len(still_sources) == 8
    assert all("(prefers-reduced-motion: reduce)" in query
               for media in still_sources for query in media.split(","))
    for ref in refs:
        assert ref.endswith(".svg") and not ref.startswith("http"), f"External image dependency: {ref}"
        assert (REPO_ROOT / ref).exists(), f"Broken local asset reference: {ref}"

    for url in REQUIRED_LINKS:
        assert url in content, f"Missing required link: {url}"
    for bad in FORBIDDEN_PATTERNS:
        assert bad not in content, f"Forbidden pattern present: {bad}"

    # Verify visual priority order: Linta AI > ArkelOps > Karstayiz & Rota Igdir
    p_linta = content.index("/linta.svg")
    p_arkel = content.index("/arkel.svg")
    p_kars = content.index("/kars.svg")
    p_igdir = content.index("/igdir.svg")
    assert p_linta < p_arkel < p_kars < p_igdir


def main() -> None:
    for fn in (test_assets_exist_and_valid, test_readme_references_and_links):
        fn()
        print(f"PASS {fn.__name__}")
    print("All animated profile checks passed.")


if __name__ == "__main__":
    main()
