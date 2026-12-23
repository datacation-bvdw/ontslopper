"""Maakt een skillbestand, een zip met alleen wat Claude nodig heeft.

Gebruik:
    python bouw_skill.py              ontslopper.skill, zonder stem, om te delen
    python bouw_skill.py --met-stem   ontslopper-persoonlijk.skill, met je eigen stem.md
"""
import pathlib
import sys
import zipfile

MAP = pathlib.Path(__file__).resolve().parent
STEM = MAP / "references" / "stem.md"
INHOUD = ["SKILL.md", "references/*.md", "scripts/check.py"]


def bestanden(met_stem=False):
    """Geeft de bestanden voor het pakket. Je eigen stem gaat alleen mee als je erom vraagt."""
    gevonden = [bestand for patroon in INHOUD for bestand in sorted(MAP.glob(patroon))]
    return gevonden if met_stem else [bestand for bestand in gevonden if bestand != STEM]


def bouw(met_stem=False):
    if met_stem and not STEM.exists():
        sys.exit("references/stem.md ontbreekt. Vraag Claude om je stem in te stellen.")
    doel = MAP / ("ontslopper-persoonlijk.skill" if met_stem else "ontslopper.skill")
    with zipfile.ZipFile(doel, "w", zipfile.ZIP_DEFLATED) as zip_bestand:
        for bestand in bestanden(met_stem):
            # Claude verwacht precies één map in de zip, met dezelfde naam als de skill.
            zip_bestand.write(bestand, "ontslopper/" + bestand.relative_to(MAP).as_posix())
    return doel


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--met-stem"]):
        sys.exit(__doc__)
    print(f"Klaar: {bouw('--met-stem' in sys.argv).name}")
