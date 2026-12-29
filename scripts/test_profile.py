"""Validation suite for enescelebii GitHub Profile README and generated SVG assets."""

from pathlib import Path
import re
import xml.etree.ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"
ASSETS_DIR = REPO_ROOT / "assets" / "v1"

EXPECTED_SVGS = [
    "hero.svg",
    "architecture.svg",
    "prod-linta.svg",
    "prod-arkelops.svg",
    "prod-karstayiz.svg",
    "prod-rotaigdir.svg",
    "exp-technatolia.svg",
    "exp-dpointgroup.svg",
    "exp-ozguryazilim.svg",
    "oss-banking-saga.svg",
    "oss-home-energy.svg",
    "oss-kafka-lab.svg",
    "oss-k8s-microservices.svg",
    "oss-rsa-jwt.svg",
    "oss-ecommerce.svg",
    "stack.svg",
    "footer.svg",
]

ANIMATED_SVGS = {"hero.svg", "architecture.svg"}

REQUIRED_LINKS = [
    "https://www.linkedin.com/in/enescelebi1/",
    "mailto:enescelebi222@gmail.com",
    "https://linta.ai/",
    "https://arkelops.com/",
    "https://karstayiz.org/",
    "https://rotaigdir.com/",
    "https://technatolia.com/",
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
    "github-readme-stats",
    "streak-stats",
    "readme-typing-svg",
    "skillicons.dev",
]


def test_all_svgs_exist_and_parse_as_valid_xml() -> None:
    for theme in ("dark", "light"):
        for filename in EXPECTED_SVGS:
            svg_path = ASSETS_DIR / theme / filename
            assert svg_path.exists(), f"Missing SVG asset: {svg_path}"
            raw = svg_path.read_text(encoding="utf-8")
            root = ET.fromstring(raw)
            assert root.tag.endswith("svg"), f"Root tag is not svg in {svg_path}"
            assert "viewBox" in root.attrib, f"Missing viewBox in {svg_path}"
            _, _, vb_w, vb_h = [float(v) for v in root.attrib["viewBox"].split()]
            assert root.findall(".//{*}text"), f"No vector text in {svg_path}"
            assert "data:image/png" not in raw and "<script" not in raw
            if filename.startswith("prod-"):
                assert root.findall("{*}svg") or root.findall("{*}image"), f"No logo in {svg_path}"
            for rect in root:
                if rect.tag.endswith("rect") and "y" in rect.attrib and "height" in rect.attrib:
                    y_val = rect.attrib["y"]
                    h_val = rect.attrib["height"]
                    if not y_val.endswith("%") and not h_val.endswith("%"):
                        assert float(y_val) + float(h_val) <= vb_h + 1.0, (
                            f"Rect overflows vertical viewBox in {svg_path}: y={y_val}, h={h_val}, vb_h={vb_h}"
                        )
            if filename in ANIMATED_SVGS:
                assert "prefers-reduced-motion: reduce" in raw, (
                    f"Animated SVG missing reduced-motion media query: {svg_path}"
                )


def test_readme_references_only_existing_local_assets() -> None:
    content = README_PATH.read_text(encoding="utf-8")
    refs = re.findall(r'(?:src|srcset)="([^"]+)"', content)
    assert len(refs) >= len(EXPECTED_SVGS) * 3, "Expected dark, light, and fallback refs for all SVGs"
    for ref in refs:
        assert not ref.startswith("http"), f"External image dependency found in README: {ref}"
        asset_path = REPO_ROOT / ref
        assert asset_path.exists(), f"Broken local asset reference in README: {ref}"


def test_readme_links_and_priority_hierarchy() -> None:
    content = README_PATH.read_text(encoding="utf-8")
    for url in REQUIRED_LINKS:
        assert url in content, f"Missing required link in README: {url}"
    for forbidden in FORBIDDEN_PATTERNS:
        assert forbidden not in content, f"Forbidden pattern found in README: {forbidden}"

    # Verify visual priority order in Production Systems section:
    # Linta AI > Arkelops > Karstayız & Rota Igdir
    pos_linta = content.index("prod-linta.svg")
    pos_arkelops = content.index("prod-arkelops.svg")
    pos_karstayiz = content.index("prod-karstayiz.svg")
    pos_rotaigdir = content.index("prod-rotaigdir.svg")
    assert pos_linta < pos_arkelops < pos_karstayiz < pos_rotaigdir, (
        "Production systems order must follow Linta AI > Arkelops > Karstayız & Rota Igdir"
    )


def main() -> None:
    tests = [
        test_all_svgs_exist_and_parse_as_valid_xml,
        test_readme_references_only_existing_local_assets,
        test_readme_links_and_priority_hierarchy,
    ]
    for fn in tests:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"All {len(tests)} profile checks passed.")


if __name__ == "__main__":
    main()
