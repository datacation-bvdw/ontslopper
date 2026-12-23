"""Maakt ontslopper.skill, een zip met alleen wat Claude nodig heeft.

Gebruik: python bouw_skill.py
"""
import pathlib
import zipfile

MAP = pathlib.Path(__file__).parent
DOEL = MAP / "ontslopper.skill"
INHOUD = ["SKILL.md", "references/*.md", "scripts/check.py"]

with zipfile.ZipFile(DOEL, "w", zipfile.ZIP_DEFLATED) as zip_bestand:
    for patroon in INHOUD:
        for bestand in sorted(MAP.glob(patroon)):
            # Claude verwacht precies een map in de zip, met dezelfde naam als de skill.
            zip_bestand.write(bestand, "ontslopper/" + bestand.relative_to(MAP).as_posix())

print(f"Klaar: {DOEL.name}")
