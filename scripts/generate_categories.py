#!/usr/bin/env python3
"""
Generoi categories.json: yhden rivin per juuritason kansio (esim. Python,
JavaScript, SQL...), sisaltaen oikean tiedostomaaran ja linkin ensimmaiseen
sisaltoon. Etusivun ("_coverpage.md") kategoriakortit lukevat taman
tiedoston suoraan selaimessa, joten kortit pysyvat aina ajan tasalla eika
niita tarvitse pitaa kasin yllä.

Sama kansioryhmittely kuin generate_readme.py:ssa, jotta lukumaarat ja
linkit tasmaavat sisallysluetteloon.

Kaytto:
    python3 scripts/generate_categories.py
"""
import json
import re
from pathlib import Path
from urllib.parse import quote

from display_names import CATEGORY_PAGE, TOP_LEVEL

TAG_COMMENT_RE = re.compile(r"^<!--\s*tags:.*-->\s*$", re.IGNORECASE)
HEADING_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)


def strip_leading_comment(text: str) -> str:
    lines = text.splitlines()
    while lines and TAG_COMMENT_RE.match(lines[0].strip()):
        lines.pop(0)
    return "\n".join(lines)


def first_heading_or_name(path: Path) -> str:
    try:
        text = strip_leading_comment(path.read_text(encoding="utf-8", errors="ignore"))
    except OSError:
        return path.stem
    m = HEADING_RE.search(text)
    if m:
        return m.group(1).strip()
    return path.stem

ROOT = Path(__file__).resolve().parent.parent

SKIP_DIRS = {".git", ".github", "scripts", "_site", "site", "_to_delete", "_to_delete_trash"}
SKIP_FILES = {"tags.md", "requirements.txt", ".gitattributes", CATEGORY_PAGE}
CONTENT_EXTS = {".md", ".txt"}

# kansionimi -> (nayttonimi, lyhenne-badge, aksenttivari): ks. display_names.py
DISPLAY = TOP_LEVEL

# Visuaalinen ryhmittely etusivun kategoriakortteja varten. Kansiorakenne
# (ja siis kaikki URL:t/linkit) pysyy TÄYSIN ennallaan - tämä vaikuttaa
# vain siihen missä ryhmässä kortti näytetään etusivulla.
GROUP_ORDER = ["Kielet", "Työkalut & kaavat", "Infra & tietoturva", "Muu"]
GROUP_OF = {
    "Bash": "Kielet",
    "Python": "Kielet",
    "JavaScript": "Kielet",
    "Java": "Kielet",
    "Html": "Kielet",
    "SQL": "Kielet",
    "MFK kaavat": "Kielet",
    "Docker_": "Työkalut & kaavat",
    "Excelit": "Työkalut & kaavat",
    "Verkot": "Infra & tietoturva",
    "Palvelimet": "Infra & tietoturva",
    "Tietoturva": "Infra & tietoturva",
    "Vinkit": "Muu",
}


# vastaa TARKALLEEN index.html:n showFeaturedExample()-JS:n regexia
# (/```+([a-z0-9]*)\n([\s\S]*?)\n```+/i) - lofytysryhma voi olla tyhja,
# joten taytyy poimia sama ENSIMMAINEN lohko kuin JS poimisi, eika vain
# etsia ensimmaista lohkoa jolla SATTUU olemaan kielimaarite.
_FIRST_FENCE_RE = re.compile(r"```+([a-zA-Z0-9]*)\n[\s\S]*?\n```+")


def first_fence_has_lang(path: Path) -> bool:
    """Palauttaa True vain jos tiedoston ENSIMMAISELLA koodilohkolla
    (sama lohko jonka esimerkkipaneelin JS-puoli poimii) on kielimaarite
    (esim. ```python). Jos ensimmainen lohko on kieleton (esim. pelkka
    hakemistopuu ```...```), paneeliin paatyisi kieleksi "text" vaikka
    tiedostossa myohemmin olisikin oikea koodilohko."""
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return False
    m = _FIRST_FENCE_RE.search(text)
    return bool(m and m.group(1))


def build_categories():
    top_dirs = sorted(
        p for p in ROOT.iterdir()
        if p.is_dir() and p.name not in SKIP_DIRS and not p.name.startswith(".")
    )

    categories = []
    for d in top_dirs:
        files = sorted(
            p for p in d.rglob("*")
            if p.is_file()
            and p.suffix.lower() in CONTENT_EXTS
            and p.name not in SKIP_FILES
        )
        if not files:
            continue
        display, badge, color = DISPLAY.get(d.name, (d.name, d.name[:2], "#6366f1"))
        first = files[0].relative_to(ROOT).as_posix()
        # docsify purkaa hash-reitit decodeURIComponentilla, joten polun
        # välilyönnit ym. pitää enkoodata (mutta ei kauttaviivoja)
        first_href = "#/" + quote(first, safe="/")
        # kortin PÄÄlinkki vie kategorian omalle yleiskatsaussivulle
        # (generate_category_pages.py), jossa kaikki kategorian tiedostot
        # on listattuna. Aiempi README-ankkuri (#/README?id=...) ei
        # vierittänyt luotettavasti oikeaan kohtaan.
        anchor = "#/" + quote(f"{d.name}/{CATEGORY_PAGE[:-3]}", safe="/")
        # esimerkkipaneelin nayte: ensimmainen tiedosto jossa OIKEASTI on
        # koodilohko (```...```), ei vain aakkosjarjestyksen ensimmainen -
        # muuten esim. pelkka arkkitehtuurikaavio-sivu paatyisi paneeliin
        # raakana tekstina ilman koodia
        example_file = files[0]
        for f in files:
            if first_fence_has_lang(f):
                example_file = f
                break
        example_title = first_heading_or_name(example_file)
        # esimerkkipaneelin fetch-osoite (ilman "#/"-etuliitettä koska tama
        # on suora staattinen polku, ei docsify-reitti)
        example = quote(example_file.relative_to(ROOT).as_posix(), safe="/")
        preview = []
        for f in files[:4]:
            title = first_heading_or_name(f)
            if title not in preview:
                preview.append(title)
        categories.append({
            "name": d.name,
            "display": display,
            "badge": badge,
            "color": color,
            "count": len(files),
            "href": anchor,
            "first_href": first_href,
            "example": example,
            "example_title": example_title,
            "preview": preview,
            "group": GROUP_OF.get(d.name, "Muu"),
        })
    categories.sort(key=lambda c: (GROUP_ORDER.index(c["group"]) if c["group"] in GROUP_ORDER else len(GROUP_ORDER), c["display"].lower()))
    return categories


def main():
    categories = build_categories()
    out = ROOT / "categories.json"
    new_text = json.dumps(categories, ensure_ascii=False, indent=2) + "\n"
    old_text = out.read_text(encoding="utf-8") if out.exists() else None
    if new_text != old_text:
        out.write_text(new_text, encoding="utf-8")
        print(f"categories.json päivitetty ({len(categories)} kategoriaa).")
    else:
        print("categories.json oli jo ajan tasalla.")


if __name__ == "__main__":
    main()
