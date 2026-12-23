# Ontslopper

Een skill voor Claude die tekst laat klinken alsof je hem zelf schreef. Hij werkt voor Nederlands en Engels, bij herschrijven en bij nieuwe tekst.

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

## Wat zit erin

| Bestand | Inhoud |
|---|---|
| `SKILL.md` | werkwijze, stem in het kort, dertien patronen, regels per soort tekst |
| `references/stem.md` | eigen teksten, uitslag van de blinde test, voorbeelden naast elkaar |
| `references/patronen.md` | alle patronen met voorbeeld, clichés uit AI-advies, consultanttaal, klassieke lijst |
| `references/engels.md` | hetzelfde voor Engels |
| `scripts/check.py` | wijst verdachte plekken aan en meet het ritme |
| `docs/onderzoek.md` | metingen, bronnen en beperkingen |
| `docs/ab-test.md` | de paren, de keuzes en welke regel eruit volgde |
| `docs/testgevallen.md` | twee teksten voor en na |
| `tests/test_check.py` | test voor het script |
| `bouw_skill.py` | maakt `ontslopper.skill` van de map |

## Controlescript los gebruiken

```
python scripts/check.py tekst.md
```

Het script heeft alleen Python nodig, zonder extra pakketten. Bovenin `check.py` staan de regels als leesbare lijst. Een patroon toevoegen is één regel met een naam en een reguliere expressie, en daarna `python tests/test_check.py` draaien.

## Zelf overnemen

Twee stukken horen bij één schrijver: het kopje "De stem" in `SKILL.md` en het bestand `references/stem.md`. Vervang die door je eigen teksten en keuzes, bijvoorbeeld door Claude een paar blinde A/B-paren te laten maken zoals in `docs/ab-test.md`. De rest is voor iedereen bruikbaar.

## Dank aan

Ideeën en indeling komen uit [De Ontslopper](https://github.com/masharawi/ontslopper), [unslop](https://github.com/theclaymethod/unslop), [humanizer](https://github.com/blader/humanizer), [humanizer-lists](https://github.com/SametDemirtas/humanizer-lists), [humanize](https://github.com/Nossie/humanize) en [stop-slop](https://github.com/hardikpandya/stop-slop), alle zes met MIT-licentie, en uit [Ontslop](https://github.com/bkogel/ontslop) van HandelAI (CC BY 4.0). De voorbeelden met een sterretje in `patronen.md` komen uit de teksten van humanizer-lists.
