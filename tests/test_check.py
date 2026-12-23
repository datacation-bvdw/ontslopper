"""Test het controlescript. Draai vanuit de hoofdmap: python3 tests/test_check.py"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))
from check import controleer  # noqa: E402


def namen(tekst, taal=None):
    return {naam for _, naam, _ in controleer(tekst, taal)[1]}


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
        "streepje (vaste regel)": "De demo — die van vrijdag — gaat door.",
        "puntkomma (vaste regel)": "We wachten nog; de koppeling is niet getest.",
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
        "Bijlage 3 staat op https://example.com/a;b en in de map.",
        "De werkdag loopt van 9.00 tot 17.00 uur, dus 8 uur per dag.",
    ]

    def test_geen_vondsten(self):
        for zin in self.ZINNEN:
            with self.subTest(zin):
                self.assertEqual(namen(zin, "nl"), set())

    def test_code_en_citaten_tellen_niet_mee(self):
        self.assertEqual(namen("Draai `a; b` en lees:\n\n> Het resultaat? Winst; altijd.\n\n```\nx; y\n```\n", "nl"), set())


if __name__ == "__main__":
    unittest.main()
