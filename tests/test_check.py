"""Test het controlescript. Draai vanuit de hoofdmap: python3 tests/test_check.py"""
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

MAP = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(MAP), str(MAP / "scripts")]
from bouw_skill import STEM, bestanden  # noqa: E402
from check import controleer, lees_vaste_regels  # noqa: E402


def namen(tekst, taal=None, vaste_regels=()):
    return {naam for _, naam, _ in controleer(tekst, taal, vaste_regels)[1]}


class VindtClaude(unittest.TestCase):
    """Zinnen waar het script iets moet vinden."""

    GEVALLEN = {
        "schijntegenstelling": "Dit is geen tool, het is een manier van werken.",
        "aanloop": "Het resultaat? Een proces dat loopt.",
        "oprechtheid benadrukken": "Eerlijk is eerlijk, dat viel tegen.",
        "belang aankondigen": "De data klopt niet, en daar zit de crux.",
        "diepzinnigheid": "De echte vraag is wie het gaat doen.",
        "vage autoriteit": "Onderzoek toont aan dat teams dit onderschatten.",
        "vertaald Engels": "Zo til je je planning naar een hoger niveau.",
        "chatrest": "Wil je dat ik de toon aanpas?",
        "gedachtestreepje": "De demo — die van vrijdag — gaat door.",
        "vet label": "- **Planning:** we starten in januari.",
        "nog in te vullen": "Beste [naam], de planning staat hieronder.",
    }

    def test_nederlands(self):
        for naam, zin in self.GEVALLEN.items():
            with self.subTest(naam):
                self.assertIn(naam, namen(zin, "nl"))

    def test_engels(self):
        for naam, zin in {
            "false contrast": "It's not a tool, it's a way of working.",
            "signpost": "Here's the thing about pilots.",
            "sincerity stressed": "The honest answer is that we don't know.",
            "stock metaphor": "The ERP link is load-bearing.",
        }.items():
            with self.subTest(naam):
                self.assertIn(naam, namen(zin, "en"))

    def test_vlak_ritme(self):
        vlak = " ".join(["Wij plannen deze week een kort overleg met het hele team."] * 14)
        self.assertLess(controleer(vlak, "nl")[3]["langste"], 22)


class LaatMensenMetRust(unittest.TestCase):
    """Gewone zinnen waar het script niets mag vinden."""

    ZINNEN = [
        "Daarnaast heb ik de planning aangepast.",
        "De deadline is donderdag en niet vrijdag.",
        "Kan ik hier nog even over nadenken?",
        "Ik zou nog even wachten met de demo, de koppeling is nog niet getest.",
        "We doen niet alleen de bouw, maar ook het beheer.",
        "We wachten nog; de koppeling is niet getest!",
        "Bijlage 3 staat op https://example.com/a;b en in de map.",
        "De werkdag loopt van 9.00 tot 17.00 uur, dus 8 uur per dag.",
    ]

    def test_geen_vondsten(self):
        for zin in self.ZINNEN:
            with self.subTest(zin):
                self.assertEqual(namen(zin, "nl"), set())

    def test_code_en_citaten_tellen_niet_mee(self):
        tekst = "Draai `a; b` en lees:\n\n> Het resultaat? Winst; altijd.\n\n```\nx; y\n```\n"
        self.assertEqual(namen(tekst, "nl", ["puntkomma"]), set())


class EigenStem(unittest.TestCase):
    """De stem hoort alleen in stem.md en gaat niet mee in de versie om te delen."""

    def lees(self, inhoud):
        with tempfile.TemporaryDirectory() as map_:
            pad = pathlib.Path(map_) / "stem.md"
            if inhoud is not None:
                pad.write_text(inhoud, encoding="utf-8")
            return lees_vaste_regels(pad)

    def test_zonder_stem(self):
        self.assertIsNone(self.lees(None))

    def test_alleen_onder_vaste_regels(self):
        stem = "# Stem\n\nVeel emoji.\n\n## Vaste regels\n\n- Geen puntkomma's.\n\n## Per soort\n\nEen uitroepteken mag.\n"
        self.assertEqual(self.lees(stem), ["puntkomma"])

    def test_vaste_regels_worden_gemeld(self):
        for woord, zin in {
            "puntkomma": "We wachten nog; de koppeling is niet getest.",
            "uitroepteken": "Tot morgen!",
            "emoji": "Tot morgen \U0001F680",
        }.items():
            with self.subTest(woord):
                self.assertIn(f"{woord} (vaste regel)", namen(zin, "nl", [woord]))

    def test_stem_niet_in_versie_om_te_delen(self):
        self.assertNotIn(STEM, bestanden())
        self.assertIn(MAP / "references" / "stem-maken.md", bestanden())


class Windows(unittest.TestCase):
    def test_emoji_en_streepje_via_de_invoer(self):
        uitvoer = subprocess.run(
            [sys.executable, str(MAP / "scripts" / "check.py"), "-"], input="De demo — met \U0001F680 — gaat door.".encode(),
            env={**os.environ, "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"}, capture_output=True)
        self.assertEqual(uitvoer.returncode, 0, uitvoer.stderr.decode())
        self.assertIn("gedachtestreepje", uitvoer.stdout.decode())


if __name__ == "__main__":
    unittest.main()
