# Een stem instellen of bijwerken

Volg dit als `references/stem.md` ontbreekt, als de stem van iemand anders is of als de schrijver zijn stem wil bijwerken. Het resultaat is een `stem.md` volgens het sjabloon onderaan. Bestaat er al een goede `stem.md`, begin dan daarmee en verander alleen wat nieuw of anders is.

## 1. Teksten verzamelen

Vraag om vijf tot tien teksten die de schrijver zelf typte, zonder AI. Liefst van verschillende soorten, zoals een bericht, een mail, een post en een stuk voor een klant, en ook Engels als dat voorkomt. Ruwe berichten zeggen meer dan gepolijste stukken. Zijn het er maar twee, begin daar dan mee.

Kun je eerdere gesprekken of verzonden mails doorzoeken, vraag dan eerst of dat mag. Gebruik alleen wat de schrijver zelf typte. Tekst die een model schreef of bijschaafde, leert je je eigen stijl terug.

Laat namen, klanten en vertrouwelijke details weg voordat je iets in `stem.md` zet.

## 2. Kijken wat opvalt

Let op:

- lengte van zinnen, de kortste en de langste
- hoe gedachten aan elkaar zitten, met een voegwoord, een komma of een nieuwe zin
- groet en afsluiting
- woorden die vaak terugkomen, en hoe zekerheid klinkt ("denk ik", "volgens mij")
- leestekens, lijstjes, hoofdletters en emoji
- vaktermen en Engels in Nederlandse zinnen

Schrijf alleen op wat in minstens twee teksten terugkomt of wat de schrijver zelf zegt. Meld wat je nog niet weet.

## 3. Vaste regels vragen

Vraag wat er nooit in een tekst mag staan. Noem een paar voorbeelden, zoals puntkomma's, uitroeptekens en emoji.

## 4. Blinde test

Maak vier tot acht paren over punten waar je na stap 2 nog aan twijfelt. Leg er hooguit vier tegelijk voor.

- Beide versies hebben dezelfde inhoud en verschillen op één punt. Dan levert elke keuze een regel op.
- Bepaal de volgorde door loting en zeg niet welke versie bij welke regel hoort.
- Vraag welke versie de schrijver zelf zou sturen, en laat ruimte voor een eigen versie. Die is vaak meer waard dan de keuze.
- Gebruik verzonnen inhoud en zeg dat erbij.

Bruikbare tegenstellingen:

| Onderwerp | Versie 1 | Versie 2 |
|---|---|---|
| Zinsbouw | gedachten verbonden | losse korte zinnen |
| Afstand tot het origineel | dicht bij de eigen woorden | netter geformuleerd |
| Drie punten in een bericht | lijstje | lopende tekst |
| Opening van een post | stelling | vraag of gebeurtenis |
| Klantdocument | formeel | los |
| Engels bericht | formeel | los |
| Reden geven | dubbele punt | voegwoord of komma |
| Einde van een mail | met slotzin | direct klaar |

Eén keuze per paar is een voorkeur en geen bewijs. Noteer het zo.

## 5. Opslaan

Laat `stem.md` zien en sla het pas op na akkoord.

- **Kun je in de map van de skill schrijven**, zoals in Claude Code, zet het bestand dan in `references/`.
- **Kan dat niet**, zoals in de Claude-app, maak dan een nieuw skillbestand. Kopieer de hele map van de skill, zet `references/stem.md` erin en maak er een zip van met één map die `ontslopper` heet. Noem het bestand `ontslopper-persoonlijk.skill`. De schrijver slaat het zelf op, en het vervangt dan de hele oude versie. Laat dus geen bestand weg.

Vertel de schrijver twee dingen:

- Deze versie is persoonlijk. Om de skill door te geven, gebruik je de algemene versie zonder `stem.md`.
- Een nieuwe algemene versie overschrijft ook de stem. Zet je eigen `stem.md` er eerst in voordat je hem opslaat.

## Sjabloon voor stem.md

Laat een kopje weg als er niets over bekend is.

```markdown
# De stem van de schrijver

Ingesteld op {datum}, op basis van {aantal} eigen teksten en een blinde test met {aantal} paren. Namen zijn weggelaten.

## Kort

{Vijf tot tien regels over groet, zinsbouw, vaste woorden, zekerheid en lijstjes.}

## Vaste regels

{Alleen wat nooit mag. Het controlescript zoekt hier naar de woorden puntkomma, uitroepteken en emoji.}

## Per soort tekst

{Alleen waar het afwijkt van SKILL.md, zoals hoe formeel een klantdocument is. Ook Engels.}

## Zelf getypt

{Drie tot tien korte voorbeelden als citaat, met de soort tekst erbij.}

## Blinde test

{Tabel met paar, gekozen, niet gekozen en regel. Daaronder wat nog niet getest is.}

## Naast elkaar

{Twee tot vijf voorbeelden met "Te glad" en "Goed".}
```
