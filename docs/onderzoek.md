# Onderzoek achter de skill

Stand van 23 december 2026.

## Wat het onderzoek veranderde

1. **Zinsbouw gaat voor woordkeus.** Woordenlijsten vinden in teksten van recente Claude-modellen bijna niets.
2. **Korte zinnen schrijven is het verkeerde advies.** Claude schrijft al te korte en te gelijke zinnen. De skill vraagt nu om gedachten te verbinden.
3. **De dubbele punt nam de plek van het gedachtestreepje in.** Het lange streepje kwam in de Nederlandse Claude-teksten niet één keer voor.
4. **Eerst schrijven, dan controleren.** Een verbodslijst vooraf leidt tot vervangende trucjes.
5. **De eigen woorden van de schrijver zijn de basis.** Modellen bootsen een persoonlijke stijl maar matig na, dus zoveel mogelijk van de eigen zin laten staan werkt beter dan imiteren.

## Eigen meting op Nederlandse tekst

De Claude-kant bestaat uit 672 teksten van Opus 5.5, Sonnet 5.5, Haiku 5.5 en Sonnet 4.5 uit [humanizer-lists](https://github.com/SametDemirtas/humanizer-lists). Het zijn mails, posts, blogs, essays, artikelen en verslagen, samen ongeveer 270.000 woorden. Chatresten en opmaak zijn voor het tellen verwijderd.

De menselijke kant bestaat uit recensies van [Hebban](https://github.com/benjaminvdb/DBRD), websites uit [LassySmall](https://github.com/UniversalDependencies/UD_Dutch-LassySmall) en kranten- en tijdschrifttekst uit [Alpino](https://github.com/UniversalDependencies/UD_Dutch-Alpino). Voor mails en blogs is er een Engelse vergelijking uit [EWT](https://github.com/UniversalDependencies/UD_English-EWT).

| Kenmerk | Claude | Recensies | Websites | Krant |
|---|---|---|---|---|
| Dubbele punt midden in de zin, per 1000 woorden | 5,7 | 1,4 | 1,7 | 1,5 |
| Rijtje van drie, per 1000 woorden | 8,1 | 4,2 | 4,9 | 3,5 |
| Schijntegenstelling, per 1000 woorden | 0,77 | 0,26 | 0,08 | 0,08 |
| ", en dat ..." als commentaar, per 1000 woorden | 0,75 | 0,11 | 0,09 | 0,06 |
| Eerlijk, oprecht, écht als nadruk, per 1000 woorden | 0,55 | 0,18 | 0,04 | 0,02 |
| Belang aankondigen, per 1000 woorden | 0,34 | 0,04 | 0,02 | 0,04 |
| "Gerust" en "je hoeft geen", per 1000 woorden | 0,56 | 0,03 | 0,02 | 0,04 |
| Vraag met direct een kort antwoord, per 1000 woorden | 1,5 | 0,3 | 0,0 | 0,5 |
| Alinea's van drie of vier zinnen | 49% | 30% | niet te meten | niet te meten |
| Tekstblok met een zin van 25 woorden of langer | 47% | 77% | 91% | 78% |

In mails en posts van Claude staan "gerust" en "je hoeft geen" samen 2,1 keer per 1000 woorden. In mails staat 4,2 keer per 1000 woorden een vraag met direct een kort antwoord.

Een tekstblok is hier 120 tot 300 woorden. Bij Engelse mails van mensen heeft 81% van de blokken een zin van 25 woorden of langer, bij Nederlandse mails van Claude 45%.

**Welke kenmerken scheiden het best?** Per blok van ongeveer 200 woorden is berekend hoe goed een kenmerk Claude van mensen onderscheidt. Bij 0,50 is er geen verschil, bij 1,00 is het altijd raak. Dit is het gemiddelde over de drie menselijke verzamelingen.

| Kenmerk | Score |
|---|---|
| Kortere zinnen | 0,79 |
| Geen lange zinnen | 0,79 |
| Dubbele punt midden in de zin | 0,76 |
| Weinig wisseling in zinslengte | 0,73 |
| Rijtjes van drie | 0,70 |
| Zinnen die met "Dat" beginnen | 0,63 |
| "Niet X maar Y" in ruime zin | 0,54 |
| Woorden als cruciaal en essentieel | 0,54 |
| Daarnaast en bovendien | 0,54 |

De schijntegenstelling scheidt slecht per blok omdat ze in de meeste teksten niet voorkomt. Komt ze voor, dan valt ze lezers op. Daarom blijft ze hoog op de lijst staan.

## Het controlescript

De grenzen in `check.py` zijn ingesteld op de verzamelingen hierboven en daarna getest op teksten die daar niet bij zaten.

| Teksten | Blokken met twee of meer meldingen | Als je opmaak niet meetelt |
|---|---|---|
| Claude, gebruikt bij het instellen | 45% | 23% |
| Claude, nieuw | 43% | 19% |
| Recensies, gebruikt bij het instellen | 9% | 8% |
| Recensies, nieuw | 10% | 10% |
| Wikipedia, nieuw | 9% | 9% |

Het script mist dus meer dan de helft en slaat bij één op de tien menselijke teksten onterecht aan. Het werkt het best op mails, waar 78% van de Claude-blokken twee of meer meldingen geeft, vooral door vette labels. Zie het als hulp bij nalezen. Het bewijst niet wie een tekst schreef.

## Bronnen

**Metingen**
- [Arize](https://arize.com/blog/anthropic-says-it-fixed-claudes-writing/) vergeleek Opus 5 en Opus 5.5 op tachtig posts. Een lijst met bekende Claude-woorden vond 9 van de 153 plekken die een lezer had aangestreept. De zes gewoontes in `engels.md` en de verwijdertest komen hiervandaan.
- [humanizer-lists](https://github.com/SametDemirtas/humanizer-lists/tree/main/nl) mat 86 Nederlandse formuleringen. Zonder opmaak en chatresten vindt die lijst 1,3% tot 3,5% van de Claude-teksten. De lijst met gewoon Nederlands dat onterecht als AI geldt, komt hiervandaan.
- [Max Nardit](https://max.nardit.com/articles/make-claude-write-like-a-human) testte verbodslijst, stembeschrijving en humanizer naast elkaar. In 8 van de 9 teksten stond een verzonnen ervaring, en die bleef elke keer staan na de redactieronde. Het zijn drie pogingen per variant, dus een aanwijzing.
- [Neerlandistiek](https://neerlandistiek.nl/2026/10/stijl-is-geen-stem/) bespreekt een onderzoek naar debatteksten in de Tweede Kamer. AI-teksten bevatten bijna altijd drie drieslagen per bijdrage, menselijke teksten gemiddeld iets meer dan één. "Niet X, maar Y" komt er ruim twee keer zo vaak in voor.

**Studies**
- [Russell e.a.](https://arxiv.org/abs/2501.15654) lieten vijf mensen die veel met AI schrijven 300 artikelen beoordelen. Hun meerderheidsoordeel zat er één keer naast. Ze letten op woorden en ook op formaliteit, originaliteit en helderheid.
- Volgens [Shaib e.a.](https://arxiv.org/abs/2509.19163) hangt het oordeel "slop" het sterkst samen met relevantie, dichtheid en toon.
- [Wang e.a.](https://arxiv.org/abs/2509.14543) en [PersonalBench](https://arxiv.org/abs/2608.19746) vonden dat modellen de stijl van gewone schrijvers matig nabootsen, ook met voorbeelden erbij. Vooral informele tekst lukt slecht.

**Richtlijnen en lijsten**
- [Anthropic over Claude Fable 5.1](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1) noemt "mannered prose", beeldspraak waar een letterlijk woord bestaat, en raadt aan om positief te beschrijven wanneer opmaak past.
- [Claudisms](https://claudisms.ai/) en een [melding bij Claude Code](https://github.com/anthropics/claude-code/issues/53454) over "load-bearing". Gebruikers melden daar dat een verbod op het woord niet blijft hangen.
- Wikipedia, Signs of AI writing. De pagina zelf was niet te openen. Volgens een [samenvatting](https://voicemoat.com/blog/words-ai-overuses) staat het lange streepje daar nu bij de historische kenmerken, met de periode 2022 tot september 2026.

## Beperkingen

- Er was geen verzameling met Nederlandse mails, LinkedIn-posts of adviesdocumenten van mensen. Een deel van de verschillen kan door de soort tekst komen.
- Claude Opus 5.6 kwam op 21 december 2026 uit. De metingen gaan over 5.5 en 4.5.
- Beeldspraak en adviesclichés zijn niet gemeten, omdat er geen strategiedocumenten in de verzameling zitten. Die lijsten zijn op ervaring gebaseerd.
- De aanpak om een stem in te stellen is met één schrijver uitgeprobeerd, met een handvol teksten en zeven paren. Dat is genoeg voor een richting en te weinig voor zekerheid.
- De skill is niet vergeleken met Claude zonder skill. Daarvoor zijn losse Claude-instanties nodig die de regels niet kennen.
- De skill is niet getest op AI-detectoren, en langs een detector komen is geen doel.
- De alinea-indeling van de websites en kranten was niet bewaard, dus die rij is alleen met recensies te vergelijken.
