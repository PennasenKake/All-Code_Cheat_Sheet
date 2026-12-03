#!/usr/bin/env python3
"""
Generoi jokaiseen juuritason kategoriakansioon (esim. Python/, Vinkit/)
yleiskatsaussivun _index.md, jossa on kategorian kaikki muistilaput
alikansioittain. Etusivun kategoriakortit ja sivupalkin kategoriaotsikot
linkittävät tälle sivulle.

Sivu generoidaan aina kokonaan uudelleen (ei käsin muokattavissa).

Käyttö:
    python3 scripts/generate_category_pages.py
"""
from pathlib import Path

from display_names import CATEGORY_PAGE, top_display
from generate_readme import (
    CONTENT_EXTS,
    ROOT,
    SKIP_DIRS,
    SKIP_FILES,
    build_dir_tree,
    emit_tree,
)


def content_files(d: Path) -> list[Path]:
    return sorted(
        p for p in d.rglob("*")
        if p.is_file()
        and p.suffix.lower() in CONTENT_EXTS
        and p.name not in SKIP_FILES
    )


def build_page(d: Path, files: list[Path]) -> str:
    lines: list[str] = []
    # Linkit ovat repon juuresta lähtien (esim. Python/x.md), kuten
    # README:ssa: docsifyn relativePath on pois päältä, joten ne toimivat
    # myös alikansiossa olevalta sivulta. Syvyys -1 -> alikansiot ##-otsikoiksi.
    emit_tree(build_dir_tree(files, d), -1, lines)
    body = "\n".join(lines).rstrip()
    count = len(files)
    noun = "muistilappu" if count == 1 else "muistilappua"
    return (
        # docsify-ignore-all: sivun omat alikansio-otsikot eivät tule
        # sivupalkkiin toiseen kertaan (sivupalkissa on jo kansiopuu)
        f"# {top_display(d.name)} <!-- {{docsify-ignore-all}} -->\n\n"
        f"{count} {noun} tässä kategoriassa.\n\n"
        f"{body}\n"
    )


def main():
    top_dirs = sorted(
        p for p in ROOT.iterdir()
        if p.is_dir() and p.name not in SKIP_DIRS and not p.name.startswith(".")
    )
    changed = []
    for d in top_dirs:
        files = content_files(d)
        page = d / CATEGORY_PAGE
        if not files:
            if page.exists():
                page.unlink()
                changed.append(page)
            continue
        new = build_page(d, files)
        old = page.read_text(encoding="utf-8") if page.exists() else None
        if new != old:
            page.write_text(new, encoding="utf-8")
            changed.append(page)
    print(f"Kategoriasivuja päivitetty: {len(changed)}")
    for c in changed:
        print(f"  {c.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
