# Ontslopper

Een skill voor Claude die tekst laat klinken alsof je hem zelf schreef. Hij werkt voor Nederlands en Engels, bij herschrijven en bij nieuwe tekst.

De patronen waaraan je Claude herkent zitten erin. Hoe jij klinkt, voeg je zelf toe, zie [Je eigen stem](#je-eigen-stem).

## Gebruiken

- Typ `/ontslopper` en plak je tekst, of vraag "ontslop dit".
- Bij mails, berichten, posts en documenten hoort hij vanzelf mee te draaien. Gebeurt dat niet, noem hem dan.
- Voor een post of mening helpt het als je twee ruwe zinnen in je eigen woorden meegeeft.

## Installeren

**Claude (web, desktop en telefoon).** Maak het skillbestand met `python bouw_skill.py` en upload `ontslopper.skill` via Plugins, Add, Upload plugin. Uitleg staat op https://claude.com/docs/skills/how-to.

**Alleen Claude Code op Windows.** Open PowerShell en draai:

```powershell
git clone <adres van deze repo> "$env:USERPROFILE\.claude\skills\ontslopper"
```

De repo is privé, dus je moet op je laptop bij GitHub ingelogd zijn. Bijwerken doe je later met `git pull` in die map. Een skill die alleen in Claude Code staat, komt niet in je Claude-account terecht. Kies daarom bij voorkeur de eerste route.

**LibreChat.** Upload de map als skill. `SKILL.md` en `references/` zijn gewone tekst. Het controlescript doet alleen mee als de agent Python kan draaien. Dit is nog niet getest.

## Je eigen stem

Zeg na het installeren "stel mijn stem in". Claude vraagt dan om vijf tot tien teksten die je zonder AI typte en laat je een paar keer blind kiezen tussen twee versies. Daaruit komt `references/stem.md`, en in de Claude-app krijg je een nieuw skillbestand om op te slaan. Zonder `stem.md` werkt de skill ook, alleen blijft de toon dan neutraal.

- **Doorgeven.** Geef de algemene `ontslopper.skill` of deze repo door. In je eigen versie zit jouw stem, en die gaat ook mee als je hem via Share in Claude deelt.
- **Bijwerken in de Claude-app.** Een nieuwe versie vervangt de hele skill, dus ook je stem. Vraag Claude om je `stem.md` in de nieuwe versie te zetten voordat je hem opslaat.
- **Werken met git.** `references/stem.md` staat in `.gitignore`. Git neemt hem niet mee in een commit en laat hem staan bij `git pull`. Bewaar zelf een kopie.

## Wat zit erin

| Bestand | Inhoud |
|---|---|
| `SKILL.md` | werkwijze, dertien patronen, regels per soort tekst |
| `references/stem.md` | jouw stem, niet in deze repo |
| `references/stem-maken.md` | stappen en sjabloon om `stem.md` te maken |
| `references/patronen.md` | alle patronen met voorbeeld, clichés uit AI-advies, consultanttaal, klassieke lijst |
| `references/engels.md` | hetzelfde voor Engels |
| `scripts/check.py` | wijst verdachte plekken aan en meet het ritme |
| `docs/onderzoek.md` | metingen, bronnen en beperkingen |
| `docs/testgevallen.md` | twee teksten voor en na |
| `tests/test_check.py` | test voor het script en het pakket |
| `bouw_skill.py` | maakt het skillbestand |

## Skillbestand maken

```
python bouw_skill.py              # ontslopper.skill, zonder stem, om te delen
python bouw_skill.py --met-stem   # ontslopper-persoonlijk.skill, met je eigen stem
```

## Controlescript los gebruiken

```
python scripts/check.py tekst.md
```

Het script heeft alleen Python nodig, zonder extra pakketten. Staat er onder "Vaste regels" in je `stem.md` iets over puntkomma's, uitroeptekens of emoji, dan meldt het script die ook.

## Meebouwen

Een patroon dat voor iedereen geldt, komt in `SKILL.md` of `references/patronen.md`, met een voor en een na. Kan het script het vinden, voeg dan bovenin `check.py` een regel toe met een naam en een reguliere expressie, zet een zin in de test en draai `python tests/test_check.py`. Een persoonlijke voorkeur hoort in je eigen `stem.md`.

## Dank aan

Ideeën en indeling komen uit [De Ontslopper](https://github.com/masharawi/ontslopper), [unslop](https://github.com/theclaymethod/unslop), [humanizer](https://github.com/blader/humanizer), [humanizer-lists](https://github.com/SametDemirtas/humanizer-lists), [humanize](https://github.com/Nossie/humanize) en [stop-slop](https://github.com/hardikpandya/stop-slop), alle zes met MIT-licentie, en uit [Ontslop](https://github.com/bkogel/ontslop) van HandelAI (CC BY 4.0). De voorbeelden met een sterretje in `patronen.md` komen uit de teksten van humanizer-lists.
