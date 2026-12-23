# Wijzigingen

## 2.2.0, 23 december 2026

- De stem staat alleen nog in `references/stem.md`. Dat bestand zit niet in de repo en niet in de algemene versie.
- Ontbreekt `stem.md`, dan stelt de skill voor om een eigen stem in te stellen. De stappen en het sjabloon staan in `references/stem-maken.md`.
- Het controlescript leest de vaste regels uit `stem.md`. Puntkomma's, uitroeptekens en emoji zijn daardoor een eigen keuze.
- `bouw_skill.py` maakt een algemene versie, en met `--met-stem` een persoonlijke.
- De persoonlijke uitslag van de blinde test is weggehaald, de methode staat in `stem-maken.md`.
- Het controlescript loopt op Windows niet meer vast op emoji en streepjes.

## 2.1.0, 23 december 2026

- Namen van personen en bedrijven weggehaald, zodat de skill te delen is.
- Het stembestand heet nu `references/stem.md`.
- De regel voor een huisstijl geldt nu voor elk bedrijf.

## 2.0.0, 23 december 2026

- Volgorde van de patronen gebaseerd op een eigen meting van Nederlandse Claude-teksten naast menselijke teksten.
- Zinsbouw bovenaan, woordenlijsten naar `references/`.
- Stem uitgebreid met eigen teksten en de uitslag van een blinde test met zeven paren.
- Regels per soort tekst aangescherpt: klantdocumenten formeel, drie of meer punten in een lijstje, geen afsluiting onder mails.
- Clichés uit AI-advies en consultanttaal toegevoegd.
- Engels in een eigen bestand.
- Controlescript met tests.

## 1.0.0, 23 december 2026

- Eerste versie in één bestand, gebaseerd op De Ontslopper, unslop en humanizer.
