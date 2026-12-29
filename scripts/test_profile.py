"""Validation suite for enescelebii GitHub Profile README (v2 editorial)."""

from pathlib import Path
import re
import xml.etree.ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"
ASSETS_DIR = REPO_ROOT / "assets"

EXPECTED_SVGS = ["header.svg", "architecture.svg"]
EXPECTED_WEBPS = [
    "preview-linta.webp",
    "preview-arkelops.webp",
    "preview-karstayiz.webp",
    "preview-rotaigdir.webp",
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
    "https://www.ozguryazilim.com.tr/",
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
    for theme in ("dark", "light"):
        for svg_name in EXPECTED_SVGS:
            p = ASSETS_DIR / theme / svg_name
            assert p.exists(), f"Missing SVG: {p}"
            raw = p.read_text(encoding="utf-8")
            root = ET.fromstring(raw)
            assert root.tag.endswith("svg"), f"Invalid SVG root: {p}"
            assert "viewBox" in root.attrib, f"Missing viewBox: {p}"
            assert "prefers-reduced-motion: reduce" in raw, f"Missing reduced-motion: {p}"

        for webp_name in EXPECTED_WEBPS:
            p = ASSETS_DIR / theme / webp_name
            assert p.exists(), f"Missing preview: {p}"
            size_kb = p.stat().st_size / 1024
            assert 10 < size_kb < 450, f"Unexpected preview size ({size_kb:.1f} KB): {p}"


def test_readme_references_and_links() -> None:
    content = README_PATH.read_text(encoding="utf-8")
    refs = re.findall(r'(?:src|srcset)="([^"]+)"', content)
    assert len(refs) == (len(EXPECTED_SVGS) + len(EXPECTED_WEBPS)) * 3
    for ref in refs:
        assert not ref.startswith("http"), f"External image dependency: {ref}"
        assert (REPO_ROOT / ref).exists(), f"Broken local asset reference: {ref}"

    for url in REQUIRED_LINKS:
        assert url in content, f"Missing required link: {url}"
    for bad in FORBIDDEN_PATTERNS:
        assert bad not in content, f"Forbidden pattern present: {bad}"

    # Verify visual priority order: Linta AI > ArkelOps > Karstayiz & Rota Igdir
    p_linta = content.index("preview-linta.webp")
    p_arkel = content.index("preview-arkelops.webp")
    p_kars = content.index("preview-karstayiz.webp")
    p_igdir = content.index("preview-rotaigdir.webp")
    assert p_linta < p_arkel < p_kars < p_igdir


def main() -> None:
    for fn in (test_assets_exist_and_valid, test_readme_references_and_links):
        fn()
        print(f"PASS {fn.__name__}")
    print("All v2 profile checks passed.")


if __name__ == "__main__":
    main()
