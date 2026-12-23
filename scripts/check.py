#!/usr/bin/env python3
"""Zoekt in een tekst naar patronen waaraan Claude te herkennen is.

Gebruik:
    python3 scripts/check.py tekst.md
    python3 scripts/check.py - < tekst.md          (tekst via de invoer)
    python3 scripts/check.py tekst.md --taal en    (anders kiest het script zelf)

Wat je terugkrijgt:
    1. Vondsten: plekken om na te kijken, met regelnummer en fragment.
    2. Dichtheid: gewone patronen die pas opvallen als ze zich opstapelen.
    3. Ritme: hoe sterk de zinslengte wisselt.

Het script wijst aan en beslist niets. Een vondst kan terecht in de tekst staan.
Wat de schrijver zelf nooit wil zien, leest het uit "## Vaste regels" in references/stem.md.
De grenzen komen uit metingen op menselijke teksten, zie docs/onderzoek.md in de repo.
Alleen de standaardbibliotheek van Python is nodig.
"""
import pathlib
import re
import statistics
import sys

STEM = pathlib.Path(__file__).resolve().parents[1] / "references" / "stem.md"

# Voorkeuren die per schrijver verschillen. Een regel gaat aan als het woord links onder
# "## Vaste regels" in stem.md staat. Zonder stem.md staan ze uit.
VASTE_REGELS = {
    "puntkomma": r"(?<!&amp)(?<!&nbsp);(?=\s|$)",
    "uitroepteken": r"!(?![\[=])",
    "emoji": r"[\u2600-\u27bf\U0001F300-\U0001FAFF]",
}

# Elke regel: (naam, regex). Hoofdletters tellen niet mee, tenzij er (?-i:...) staat.
# VONDSTEN meld je altijd. Ze komen in menselijke tekst bijna niet voor.
VONDSTEN_ALGEMEEN = [
    ("gedachtestreepje", r"—|(?<=\s)–(?=\s)|(?<=\w)\s--\s(?=\w)"),
    ("vet label", r"^\s*(?:[-*•]|\d+[.)])?\s*\*\*[^*\n]{2,60}(?::\*\*|\*\*\s?:)"),
    ("emoji als opsommingsteken", r"^\s*[-*]?\s*[\u2705\u2714\u2728\u27a1\U0001F300-\U0001FAFF]"),
    ("nog in te vullen", r"\[(?!aanvullen)[^\]\n]{2,40}\](?!\()"),
]

VONDSTEN = {
    "nl": [
        ("schijntegenstelling",
         r"\b(?:is|was|zijn|waren) (?:geen|niet)\b[^.!?\n]{2,70}[.,:] ?(?:het|dat|dit|ze) (?:is|was|zijn|gaat|draait|betekent)\b"
         r"|\b(?:gaat|draait|ging|draaide)(?: \w+){0,2} niet (?:alleen |meer |zozeer )?(?:om|over)\b"
         r"|\bniet (?:zomaar|slechts|simpelweg) (?:een|de|het|iets)\b"
         r"|\bniet (omdat|doordat|door|om|voor|met)\b[^.!?\n]{2,70}\bmaar \1\b"
         r"|\bminder [\w-]+,? (?:en )?meer [\w-]+"
         r"|\bmeer dan (?:alleen|zomaar|enkel) "),
        ("aanloop",
         r"\b(?:het resultaat|het gevolg|het effect|het mooiste|het lastigste|het goede nieuws|de reden|de oplossing"
         r"|de conclusie|mijn advies|ons advies|eerlijk|spoiler|en het mooie|één ding)\s?(?:\?|:)"
         r"|\b(?:laten we (?:eens|eerlijk|beginnen|kijken)|goed om te weten|belangrijk om te weten|wat (?:hier )?opvalt)\b"
         r"|\b(?:kort gezegd|samengevat|kort samengevat|al met al)\s?[,:]"),
        ("oprechtheid benadrukken",
         r"\b(?:eerlijk is eerlijk|eerlijk gezegd|om eerlijk te zijn|ik (?:zal|ga|moet|wil) (?:heel )?eerlijk|het eerlijke antwoord|oprecht)\b|\bécht\w*"),
        ("belang aankondigen",
         r"\b(?:en )?(?:precies|juist) (?:dat|daar|daarom|hier) (?:is|zit|ligt|maakt|gaat|wringt)\b"
         r"|\b(?:dat|dit) maakt (?:echt |juist )?(?:het|een wereld van) verschil\b"
         r"|\b(?:daar|hier) (?:zit|ligt) (?:hem )?(?:de|het) (?:echte )?(?:winst|kracht|verschil|kern|waarde|crux|uitdaging)\b"
         r"|\ben dat is (?:precies|juist|misschien wel)\b|\bdat is waar het om (?:gaat|draait)\b"),
        ("diepzinnigheid",
         r"\b(?:de echte vraag|in de kern|(?:uiteindelijk|in essentie) (?:gaat|draait) het|het echte werk|de sleutel (?:tot|is)|staat of valt met)\b"),
        ("vage autoriteit",
         r"\b(?:onderzoek (?:toont|laat zien|wijst uit|bewijst)|studies (?:tonen|laten zien)|experts? (?:zeggen|stellen|zijn het)|het is bekend dat)\b"),
        ("vertaald Engels",
         r"\bduik(?:en)? (?:we )?(?:dieper )?in (?:de|het|een)\b|\bnaar (?:een|het) (?:hoger|volgend|volgende) niveau\b"
         r"|\bin (?:een|de) (?:wereld|tijd) (?:waarin|van vandaag)\b|\bsnel veranderende\b|\bnaadloos|\bgame-?changer"
         r"|\bvolle(?:dige)? potentieel\b|\bontgrendel|\bomarm(?:en|t)?\b|\bresoneer|\baan het einde van de dag\b"
         r"|\bkijk(?:en)? ernaar uit\b|\bdat gezegd hebbende\b|\bnavigeren door\b"),
        ("chatrest",
         r"\b(?:wil je|wilt u) dat ik (?:de|het|een|er|deze|dit)\b|\bhier is (?:je|een|de|uw) (?:\w+ )?(?:tekst|versie|concept|mail|e-mail|post|bericht|opzet)\b"
         r"|\bgoede vraag\b|\bje hebt (?:helemaal |volkomen )?gelijk\b|\bals ai-(?:taal)?model\b|\bik hoop dat deze (?:mail|tekst|e-mail)\b"),
    ],
    "en": [
        ("false contrast",
         r"(?:\b(?:is|was|are|were)(?:n't| not)|'(?:s|re) not) (?:just |only |simply |merely |about )?[^.!?\n]{2,70}[.,:] ?(?:it|that|this|they)(?:'s| is| was|'re| are)\b"
         r"|\bnot (?:just|only|merely|simply)\b[^.!?\n]{2,80}\bbut\b|\bless [\w-]+,? (?:and )?more [\w-]+\b|\bmore than just\b"
         r"|\bnot because\b[^.!?\n]{2,70}\bbut because\b"),
        ("signpost",
         r"\bhere(?:'s| is) (?:what|why|where|how|the (?:thing|part|catch|kicker|short|good|bad))\b|\blet's (?:dive|break|unpack|explore|be honest|look)\b"
         r"|\bthe (?:result|catch|kicker|good news|best part|hard part|upshot|short version)\s?(?:\?|:|is)|\bin short,|\bto be clear\b|\bput simply\b"),
        ("importance announced",
         r"\b(?:this|that|it) (?:really |actually )?matters\b|\bmatters (?:because|most|more)\b|\bworth (?:noting|knowing|remembering|flagging|calling out|a look|paying)\b"
         r"|\bthat(?:'s| is) the (?:whole |real )?(?:point|trick|game|difference|win)\b|\bthe key (?:point|takeaway|insight|thing)\b"),
        ("sincerity stressed", r"\bhonest(?:ly)?\b(?! with| about)|\bgenuine(?:ly)?\b|\btruly\b|\bthe real (?:question|issue|problem|work|value)\b"),
        ("stock metaphor",
         r"\bload[- ]bearing\b|\bearn(?:s|ed)? (?:its|their|your) (?:keep|place|spot)\b|\bheavy lifting\b|\bdoing (?:a lot of |the |real )?work\b"
         r"|\bnorth star\b|\bmoving parts\b|\bunder the hood\b|\bblast radius\b|\bdouble-edged\b|\blow-hanging\b"),
        ("twist", r"\b(?:the trap|the catch|the tricky part|the irony) (?:is|here)\b|\bbut here's\b"),
        ("vague authority", r"\b(?:studies|research|experts?|data) (?:show|shows|suggests?|say|agree)\b(?! (?:by|from))"),
        ("tacked-on -ing clause",
         r", (?:ensuring|highlighting|underscoring|reflecting|enabling|allowing|contributing|fostering|making it|showcasing|emphasi[sz]ing)\b"),
        ("AI vocabulary",
         r"\b(?:delv(?:e|es|ing)|tapestry|testament|pivotal|seamless(?:ly)?|leverag(?:e|es|ing)|foster(?:s|ing)?|underscores?|showcas(?:e|es|ing)"
         r"|realm|intricate|vibrant|holistic|transformative|game-?chang(?:er|ing)|ever-(?:evolving|changing)|navigat(?:e|ing) the)\b"),
        ("chat leftover",
         r"\bhope this (?:email |message )?finds you\b|\bgreat question\b|\byou're absolutely right\b|\bwould you like me to\b|\bhere(?:'s| is) (?:a|the|your) (?:draft|revised|polished)\b"),
    ],
}

# DICHTHEID telt gewone patronen. (naam, regex, grens per 1000 woorden, minimaal aantal)
# De grens ligt boven wat negen op de tien menselijke tekstblokken halen.
DICHTHEID = {
    "nl": [
        ("dubbele punt midden in de zin", r"[a-zà-ÿ\"”)]: (?=[a-zà-ÿ\"“'0-9])", 7, 2),
        ("rijtje van drie", r"\b[\w'-]+(?: [\w'-]+){0,3}, [\w'-]+(?: [\w'-]+){0,3},? (?:en|of) [\w'-]+", 12, 3),
        ("vraag met direct een kort antwoord", r"\?[\"”]? (?-i:[A-ZÀ-Ý])[^.!?\n]{0,45}[.!]", 3, 2),
        ("zin die begint met Dat", r"(?-i:(?:^|(?<=[.!?] ))Dat )", 9, 2),
        ("stopwoorden van Claude",
         r"\bgerust\b|\bje hoeft (?:geen|niet|er)\b|\bmisschien wel (?:de|het)\b|\been plek waar\b|\bdan je denkt\b|\bof je nu\b|, ook als\b|, en dat\b", 5, 2),
        ("nadrukwoorden", r"\b(?:juist|precies|bewust|concrete?|heldere?|scherpe?|simpelweg|daadwerkelijk|expliciete?)\b", 9, 2),
        ("opgeblazen woorden",
         r"\b(?:cruciaal|cruciale|essentieel|essentiële|robuuste?|moeiteloos|waardevolle?|baanbrekende?|ongekende?|krachtige?|unieke?|optimaliseren|waarborgen|benutten|faciliteren)\b", 7, 2),
        ("consultanttaal",
         r"\b(?:borgen|geborgd|handvatten|vertaalslag|stip op de horizon|draagvlak|aanvliegen|middels|teneinde|derhalve|hetgeen|dient te|met betrekking tot|in het kader van)\b", 6, 2),
    ],
    "en": [
        ("colon inside a sentence", r"[a-z\"”)]: (?=[a-z\"“'0-9])", 8, 2),
        ("list of three", r"\b[\w'-]+(?: [\w'-]+){0,3}, [\w'-]+(?: [\w'-]+){0,3},? (?:and|or) [\w'-]+", 14, 3),
        ("question with an instant answer", r"\?[\"”]? (?-i:[A-Z])[^.!?\n]{0,45}[.!]", 5, 2),
        ("emphasis words", r"\b(?:actually|really|exactly|precisely|deliberately|quietly|simply|clearly|explicit(?:ly)?)\b", 9, 3),
        ("inflated words", r"\b(?:crucial|robust|powerful|comprehensive|valuable|significant(?:ly)?|landscape|insights?|ensure|enhance[sd]?|streamline[sd]?)\b", 9, 3),
    ],
}

NL_WOORDEN = {"de", "het", "een", "en", "van", "niet", "ik", "dat", "is", "je", "we", "voor", "met", "zijn"}
EN_WOORDEN = {"the", "a", "and", "of", "not", "i", "that", "is", "you", "we", "for", "with", "are", "to"}


def lees_vaste_regels(pad=STEM):
    """Geeft de vaste regels uit stem.md, of None als dat bestand er niet is."""
    if not pad.exists():
        return None
    stem = pad.read_text(encoding="utf-8")
    stuk = re.search(r"^## Vaste regels[ \t]*\n(.*?)(?=^## |\Z)", stem, flags=re.S | re.M)
    regels = stuk.group(1).lower() if stuk else ""
    return [woord for woord in VASTE_REGELS if woord in regels]


def kies_taal(tekst):
    woorden = re.findall(r"[a-z]+", tekst.lower())
    nl = sum(w in NL_WOORDEN for w in woorden)
    en = sum(w in EN_WOORDEN for w in woorden)
    return "nl" if nl >= en else "en"


def maak_schoon(tekst):
    """Verwijdert wat geen lopende tekst is, maar houdt elke regel op zijn plek."""
    leeg = lambda m: "\n" * m.group(0).count("\n")
    tekst = tekst.replace("\u2019", "'")                              # gekrulde apostrof
    tekst = re.sub(r"\A---\n.*?\n---\n", leeg, tekst, flags=re.S)   # metadata bovenaan
    tekst = re.sub(r"```.*?```", leeg, tekst, flags=re.S)            # codeblokken
    tekst = re.sub(r"`[^`\n]*`", "code", tekst)                      # code in de zin
    tekst = re.sub(r"\]\([^)\n]*\)", "]()", tekst)                   # adressen van links
    tekst = re.sub(r"https?://\S+", "link", tekst)
    tekst = re.sub(r"^>.*$", "", tekst, flags=re.M)                  # citaten van anderen
    return tekst


def alineas(tekst):
    """Geeft alleen lopende alinea's terug, zonder koppen, tabellen en opsommingen."""
    resultaat = []
    for blok in re.split(r"\n\s*\n", tekst):
        regels = [r for r in blok.split("\n") if not re.match(r"\s*(#|\||[-*•]\s|\d+[.)]\s)", r)]
        alinea = re.sub(r"[*_]+", "", " ".join(regels)).strip()
        if len(alinea.split()) >= 5:
            resultaat.append(alinea)
    return resultaat


def zinnen(alinea):
    alinea = re.sub(r"(\d)\.(\d)", r"\1,\2", alinea)
    alinea = re.sub(r"\b(dhr|mevr|bijv|bv|ca|nr|dr|drs|ir|ing|mr|mrs|etc|incl|excl|vs|e\.g|i\.e|o\.a|m\.b\.t|d\.w\.z)\.", r"\1", alinea, flags=re.I)
    return [z for z in re.split(r"(?<=[.!?…])[\"”')]*\s+(?=[\"“'(]?[A-ZÀ-Ý0-9])", alinea) if z.split()]


def controleer(tekst, taal=None, vaste_regels=()):
    """Geeft (taal, vondsten, dichtheid, ritme) terug."""
    taal = taal or kies_taal(tekst)
    schoon = maak_schoon(tekst)
    eigen = [(f"{woord} (vaste regel)", VASTE_REGELS[woord]) for woord in vaste_regels]
    vondsten = []
    for naam, patroon in VONDSTEN_ALGEMEEN + eigen + VONDSTEN[taal]:
        for m in re.finditer(patroon, schoon, flags=re.I | re.M):
            regel = schoon.count("\n", 0, m.start() + len(m.group(0)) - len(m.group(0).lstrip())) + 1
            start, eind = max(0, m.start() - 25), min(len(schoon), m.end() + 25)
            vondsten.append((regel, naam, " ".join(schoon[start:eind].split())))
    vondsten.sort()

    lopend = alineas(schoon)
    platte_tekst = "\n".join(lopend)
    aantal = len(platte_tekst.split())
    dichtheid, ritme = [], None
    if aantal >= 60:
        for naam, patroon, grens, minimaal in DICHTHEID[taal]:
            n = len(re.findall(patroon, platte_tekst, flags=re.I | re.M))
            if n >= minimaal and n / aantal * 1000 > grens:
                dichtheid.append((naam, n, aantal))
    lengtes = [len(z.split()) for a in lopend for z in zinnen(a)]
    if aantal >= 120 and len(lengtes) >= 5:
        ritme = {"gemiddeld": statistics.mean(lengtes), "spreiding": statistics.pstdev(lengtes),
                 "langste": max(lengtes), "kortste": min(lengtes), "zinnen": len(lengtes)}
    return taal, vondsten, dichtheid, ritme


def main():
    # Oudere Python op Windows gebruikt een andere tekenset en loopt dan vast op emoji en streepjes.
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    argumenten = sys.argv[1:]
    taal = None
    if "--taal" in argumenten:
        plek = argumenten.index("--taal")
        taal = argumenten[plek + 1]
        del argumenten[plek:plek + 2]
    if len(argumenten) != 1 or taal not in (None, "nl", "en"):
        sys.exit(__doc__)
    if argumenten[0] == "-":
        tekst = sys.stdin.read()
    else:
        with open(argumenten[0], encoding="utf-8") as bestand:
            tekst = bestand.read()

    vaste_regels = lees_vaste_regels()
    taal, vondsten, dichtheid, ritme = controleer(tekst, taal, vaste_regels or ())
    if vaste_regels is None:
        print("Geen stem.md gevonden, dus alleen de algemene patronen zijn nagekeken.")
    print(f"Taal: {taal}. Vondsten: {len(vondsten)}.")
    for regel, naam, fragment in vondsten[:30]:
        print(f"  regel {regel}: {naam} | {fragment}")
    if len(vondsten) > 30:
        print(f"  en nog {len(vondsten) - 30} andere")
    for naam, n, aantal in dichtheid:
        print(f"  te vaak: {naam}, {n} keer in {aantal} woorden")
    if ritme:
        oordeel = "vlak, voeg gedachten samen die bij elkaar horen" if ritme["langste"] < LANGSTE_ZIN else "in orde"
        print("Ritme: gemiddeld {gemiddeld:.0f} woorden per zin, kortste {kortste}, langste {langste}. "
              "Oordeel: ".format(**ritme) + oordeel)


# In een tekst van 120 woorden of meer schrijven mensen bijna altijd een zin van 22 woorden of langer.
LANGSTE_ZIN = 22

if __name__ == "__main__":
    main()
