#!/usr/bin/env python3
"""Checks for README.md and the SVGs it uses. Run: python scripts/test_profile.py"""

from pathlib import Path
import re
import xml.etree.ElementTree as ET

import build_profile

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")


def test_images_exist_and_svgs_parse():
    refs = re.findall(r'(?:src|srcset)="([^"]+)"', README)
    assert refs
    for ref in refs:
        assert not ref.startswith("http"), f"External image: {ref}"
        ET.parse(ROOT / ref)


def test_svgs_match_generator():
    for theme, t in build_profile.THEMES.items():
        for size in ("wide", "narrow"):
            for name in ("hero", "architecture"):
                path = build_profile.OUT / f"{name}-{size}-{theme}.svg"
                expected = getattr(build_profile, name)(t, size == "narrow")
                assert path.read_text(encoding="utf-8") == expected, f"Stale: {path.name}"


def test_section_links_resolve():
    slugs = {h.strip().lower().replace(" ", "-") for h in re.findall(r"^## (.+)$", README, re.M)}
    for anchor in re.findall(r'href="#([^"]+)"', README):
        assert anchor in slugs, f"Broken section link: #{anchor}"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
