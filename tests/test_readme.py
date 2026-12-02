"""Checks for the showcase repository: links, figures, diagrams, private data."""
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
READMES = [ROOT / "README.md", ROOT / "README.fr.md"]
EN, FR = (p.read_text(encoding="utf-8") for p in READMES)
PUBLIC_FILES = READMES + [ROOT / "LICENSE"] + sorted((ROOT / "docs").glob("*.svg"))


def local_targets(text):
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if not re.match(r"[a-z]+://|#|mailto:", target):
            yield target


@pytest.mark.parametrize("readme", READMES, ids=lambda p: p.name)
def test_local_links_and_images_exist(readme):
    targets = list(local_targets(readme.read_text(encoding="utf-8")))
    assert targets, "expected at least one local link or image"
    missing = [t for t in targets if not (ROOT / t).exists()]
    assert not missing, f"missing files: {missing}"


def numbers(text):
    """Figures of a README, normalised: '1 020' / '1,020' -> '1020', '85,4' -> '85.4'."""
    text = re.sub(r"\(https?://[^)]*\)|\(docs/[^)]*\)|Qwen[\w.-]+|Kev-[\w.]+|CC BY 4\.0", "", text)
    text = re.sub(r"(?<=\d)[   ,](?=\d{3}\b)", "", text)  # thousands separators
    text = re.sub(r"(?<=\d),(?=\d)", ".", text)  # French decimal comma
    return sorted(re.findall(r"\d+(?:\.\d+)?", text))


def test_english_and_french_give_the_same_figures():
    assert numbers(EN) == numbers(FR)


@pytest.mark.parametrize("text", [EN, FR], ids=["en", "fr"])
def test_figures_are_consistent(text):
    norm = re.sub(r"(?<=\d),(?=\d{1,2}\b)", ".", text.replace("1 020", "1,020"))
    assert re.search(r"90\.39 % \(922 / 1,020\)", norm)
    assert round(922 / 1020 * 100, 2) == 90.39
    assert re.search(r"205 / 240 \(85\.4 %\)", norm)
    assert round(205 / 240 * 100, 1) == 85.4
    sizes = re.search(r"2\.57 G\w+ .*?1\.52 G\w+.*?0\.94 G\w+.*?0\.11 G\w+", norm)
    assert sizes, "app size breakdown not found"
    assert round(1.52 + 0.94 + 0.11, 2) == 2.57
    assert norm.count("224") >= 2  # pass mark stated for exam and verification


@pytest.mark.parametrize("svg", sorted((ROOT / "docs").glob("*.svg")), ids=lambda p: p.name)
def test_diagrams_are_valid_svg_with_title(svg):
    root = ET.parse(svg).getroot()
    assert root.tag.endswith("svg")
    assert root.find("{http://www.w3.org/2000/svg}title") is not None


@pytest.mark.parametrize("gif", sorted((ROOT / "docs").glob("*.gif")), ids=lambda p: p.name)
def test_previews_are_gifs(gif):
    assert gif.read_bytes()[:6] in (b"GIF87a", b"GIF89a")


PRIVATE = {
    "e-mail address": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "local path": r"(/home/|/Users/|[A-Z]:\\\\)",
    "IPv4 address": r"\b\d{1,3}(\.\d{1,3}){3}\b",
    "API key": r"(sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,})",
    "excluded company name": r"\bdell\b",
}


@pytest.mark.parametrize("path", PUBLIC_FILES, ids=lambda p: p.name)
def test_no_private_data(path):
    text = path.read_text(encoding="utf-8")
    found = {k: m.group(0) for k, rx in PRIVATE.items() if (m := re.search(rx, text, re.I))}
    assert not found, found
