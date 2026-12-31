# Dokumentation: Video-værksted 1.9

[In English](documentation.md)

Åbn `index.html` i Chrome eller Edge på en computer. Mappen `lib` skal ligge ved siden af. Appen virker uden net. Kun udskriften af tale skal bruge nettet, første gang den bliver brugt, og den virker kun på hjemmesiden.

## Sådan laver du en video

1. Vælg videotype, format og videoens sprog.
2. Indsæt artiklen, og tryk "Kopiér prompt", hvis du vil have hjælp fra en AI-tjeneste. Ellers skriver du selv manuskriptet. Én linje er én scene.
3. Tryk "Del op i scener".
4. Træk fotos og klip ind, eller tryk "Vælg filer". Flere filer bliver fordelt på de scener, der mangler et billede.
5. Klik på det vigtigste i hvert billede, zoom ind efter behov, og skriv kredit.
6. Tryk "Optag", og indtal speak til hver scene. Du kan også springe speaken over.
7. Tryk "Lav video". Appen viser først det, du bør se efter.

"Vis et eksempel" laver en opdigtet video, du kan øve dig på.

## Manuskript

- Rettede og flyttede linjer beholder deres billede. Bliver scener fjernet, får du det at vide først.
- "Tjek tallet" betyder, at et tal i manuskriptet ikke står i artiklen. Appen kontrollerer ikke andet. Du skal selv læse manuskriptet igennem.
- Indsæt ikke fortroligt materiale i en AI-tjeneste.

## Videotyper

| Type | Længde | Til |
|---|---|---|
| Nyhed | 15-30 sekunder | Hurtig opsummering |
| Forklaret | 45-90 sekunder | Forklaring med fx kort og grafik |
| I dybden | 2-4 minutter | Længere fortælling med fx interviewklip |

Typen styrer prompten og den anbefalede længde. Den laver ikke selv kort, grafik eller animationer. Dem laver du i søsterværktøjerne og sætter ind som billeder.

## Særlige scener

Vælg scenetypen øverst i scenens felter, eller skriv den i manuskriptet:

```
TAL: 120 | Der er plads til 120 både
CITAT: Vi har glædet os i to år | Mette Måge, havnefoged
KAPITEL: Del 1 | Derfor blev havnen lukket
KAPITEL: Hvad sker der nu?
```

- **Stort tal** viser tallet stort med en forklaring under. Skriver du kun `TAL: Der er plads til 120 både`, finder appen selv det første tal. Kontrollér det.
- **Citat** viser citatet med navn og titel. Appen kontrollerer ikke, om citatet er ordret.
- **Kapitel** deler en længere video op.
- Et billede er valgfrit og bliver gjort mørkere, så teksten kan læses.
- **Navneskilt:** Skriv navn og titel i en almindelig scene, fx på et interviewklip. Skiltet står på skærmen i hele scenen. Fortsætter klippet i en ny scene, skal navnet skrives igen, hvis skiltet stadig skal vises.

I Forklaret og I dybden beder prompten AI-tjenesten om at foreslå særlige scener, hvor de hjælper.

## Skabeloner

Under "Skabeloner" kan du vælge mellem ni færdige udtryk: Klassisk, Delt skærm, Bjælke, Ord for ord, Dokumentar, Magasin, Plakat, Rolig og Telegram. De små billeder viser din egen scene i det valgte format. En skabelon ændrer form, skrift og bevægelse, men ikke farver, logo eller indhold. Egne placeringer bliver nulstillet, og en egen skrifttype bliver beholdt. Bagefter kan du ændre alt og gemme det som dit eget layout.

Ved delt skærm står billede og tekst hver for sig. Scener uden tekst på skærmen fylder hele billedet.

## Alle formater på én gang

"Lav video i alle tre formater" laver 9:16, 1:1 og 16:9 efter hinanden. Kontrollér beskæringen i hvert format først. Browseren kan spørge, om siden må hente flere filer. Er der en, du ikke fik, kan du hente den igen i vinduet bagefter.

## Bevægelser

- **Teksten kommer ind:** glider ind, toner frem, stiger op, springer frem, ord for ord, skrives som på maskine eller står der med det samme. Den kan også tone ud igen. Hele teksten er altid fremme, før halvdelen af scenen er gået.
- **Skift mellem scener:** blød overgang, klip, skub, stryg hen over, zoom eller gennem kantfarven. Et klip, der fortsætter i næste scene, får intet skift.
- "Se bevægelsen" afspiller den valgte scene.

I store tal, citater og kapitler kommer teksten linje for linje, når du har valgt ord for ord eller skrivemaskine. Slutbilledets tekst har sin egen bevægelse.

## Tekstens udseende

Der er seks tekststile: Kasse med kant, Linje for linje, Hvid tekst uden kasse, Farvet kasse, Bjælke i fuld bredde og Delt. Stil og tekststørrelse (70-140 %) gælder hele videoen. Er teksten lang, bliver den gjort mindre, så den ikke bliver skåret af.

## Eget layout

Tryk "Tilpas layout" under videoen. Træk tekst, navneskilt, kredit, mærkat og logo på plads, eller vælg et element og brug piletasterne (Skift giver større skridt). Elementerne klikker på plads ved midten og ved de sikre kanter.

- Placeringen gælder alle almindelige scener i det valgte format. "Brug også i de andre formater" kopierer den. Store tal, citater og kapitler står altid midt på, men følger justering, skrift og størrelse.
- I 9:16 advarer appen, hvis noget ligger, hvor sociale medier har knapper.
- Du kan også ændre justering, største tekstbredde, runde hjørner, logoets størrelse og skrifttype. Egen skrifttype kan være TTF, OTF eller WOFF. Brug kun en skrifttype, I har ret til, for den følger med i projektfilen.
- "Gem layout" gemmer det hele under et navn i browseren, også farver, tekststil og slutbillede. Skal en kollega have layoutet, så tryk "Gem som fil" og send filen. Kollegaen trykker "Åbn layoutfil" eller trækker den ind i vinduet. Logo og egen skrifttype følger med, men ikke din kredit.
- "Vis streg i kantfarven ved teksten" tænder og slukker for stregen i alle tekststile, særlige scener og navneskilte. Slutbilledets streg har sit eget flueben.

## Slutbillede

Klik på "Slutbillede" sidst i scenerækken. Du kan ændre tekst, linjen under, kredit, baggrund, justering, størrelse, streg og varighed. Baggrunden kan være en farve eller et foto. "Tilpas layout" flytter delene hver for sig.

## AI-klienter

Vælg klient over "Kopiér prompt": ChatGPT, Claude, Google Gemini, Microsoft Copilot, Perplexity eller Mistral Le Chat. Opgaven er den samme, men hver prompt beder klienten lade være med det, den ellers kan finde på, fx at søge på nettet eller svare i et særskilt dokument. Du kan sætte hele svaret ind. Appen finder selv kodeblokken og fjerner kildenumre.

## Fotos og klip

- Fotos: JPG, PNG og WebP. HEIC virker kun, hvis browseren kan læse det. Klip: MP4, MOV og WebM. Kan et klip ikke læses, så gem det som MP4 med H.264.
- Klik eller træk i billedet for at flytte rammen, og brug "Zoom" for at beskære tættere. Efter et klik kan du også zoome med musehjulet eller med + og -. Hvert format husker sin egen beskæring.
- Et foto eller klip kan bruges i flere scener. Vælg det under "Brug et billede eller klip fra videoen igen", eller tryk "Ny scene med samme billede". Kreditten er fælles, men hver scene har sin egen beskæring og bevægelse.
- "Vis hele billedet" beskærer ikke, men lægger billedet på en sløret eller ensfarvet bund.
- **Klip over flere scener:** Tryk "Ny scene, hvor klippet fortsætter". Billede og lyd løber videre uden hul, mens teksten skifter. Fylder scenen allerede hele klippet, bliver den delt i to. Varigheden kan rettes i hver scene.
- **Del et klip op i scener:** Tryk "Del klippet op i scener". Appen finder skift i billedet og pauser i talen og viser et forslag med små billeder. Vælg, hvad der skal deles efter, og hvor mange scener du vil have. Har du allerede skrevet manuskript, bliver stykkerne lagt i de næste scener, der mangler billede. Bløde overgange i klippet bliver ikke fundet, og appen ved ikke, hvad der bliver sagt. En pause kan derfor ligge midt i en sætning.
- Scener uden tekst bliver stående, når du trykker "Del op i scener" ved manuskriptet.
- **Ét klip til hele videoen:** Sæt klippet ind, og tryk "Fordel klippet over scenerne". Appen deler det efter, hvor lang tid teksten eller speaken i hver scene tager. Vælg alle scener eller kun nogle af dem. Tryk igen, hvis du ændrer teksterne. Er klippet for kort, står sidste billede stille til sidst.
- **Lyden fra klip** kan slås fra i den enkelte scene eller på alle klip på én gang.
- SVG-grafik fra søsterværktøjerne kan bruges som billede og bliver vist hel.
- **Varighed for alle scener** sætter samme længde på alle scener på én gang og erstatter deres egne varigheder. Bagefter kan du give enkelte scener deres egen. Har en scene længere speak, varer den så længe som speaken. Er et klip delt efter sceneskift, flytter en fælles varighed snittene.
- Kreditten hedder "Video:" eller "Arkivvideo:" på klip og "Foto:" eller "Arkivfoto:" på fotos. Begge kan også være illustration eller grafik.
- Er klippet kortere end scenen, bliver sidste billede stående.

## Lyd

- Tavshed før og efter speaken bliver skåret fra, og lydstyrken bliver gjort ens fra scene til scene.
- Lyden fra et klip bliver dæmpet, når scenen har speak. Musik bliver dæmpet under begge dele.
- Der følger ingen musik med. Brug kun musik, I har ret til at bruge i video på nettet.

## Slør og peg

Vælg en scene med et billede eller et klip. Under "Slør og peg" kan du vælge **Slør**, **Pil**, **Cirkel** eller **Spotlight**. Træk feltet på plads i den store visning, og træk i den hvide firkant for at ændre størrelse.

- **Slør** hører til filen. Bruger du billedet i flere scener eller på slutbilledet, er det sløret alle steder. Pile, cirkler og spotlight hører til den enkelte scene.
- **Brug et ensfarvet felt til nummerplader og tekst.** En sløring kan i nogle tilfælde give et fingerpeg om det, der står bag. Det kan et ensfarvet felt ikke.
- Lav feltet rigeligt stort. Et ansigt kan også genkendes på hår, tøj, stemme og omgivelser.
- **Klip:** Flyt feltet på et andet tidspunkt, så følger det med derimellem. "Følg motivet herfra" gør arbejdet for dig og siger til, hvis motivet bliver tabt, fx når nogen går foran. Ret feltet der, og følg videre.
- **Se altid hele klippet igennem, før du deler det.** Den automatiske følgning kan tage fejl uden at opdage det.
- **Projektfilen indeholder originalen uden sløring.** Den færdige video, stillbilledet og undertekstfilen gør ikke. Beskæringsfeltet og de små billeder i venstre side viser også originalen, men kun for dig.
- "Vises efter" og "Forsvinder efter" styrer, hvornår en pil, cirkel eller spotlight er fremme i scenen.
- Tastatur: Piletasterne flytter, Shift gør skridtet større, + og - ændrer størrelsen, og Delete fjerner.
- Der kan være 12 sløringer på en fil og otte pile, cirkler og spotlights i en scene. I scener med store tal, citater og kapitler virker kun sløringen.

## Udskrift og undertekster

Appen kan skrive ned, hvad der bliver sagt på dansk i et klip eller en lydfil, og lave det til scener med undertekster.

1. Sæt klippet eller lydfilen ind, og tryk "Skriv ned, hvad der bliver sagt". Første gang henter browseren omkring 165 MB. Lyden bliver på din computer.
2. Tryk på tiden ud for en linje for at høre den. Ret teksten direkte i feltet.
3. Sæt kryds ved de linjer, du vil bruge, og tryk "Lav scener".

- **Lyt til alt, du bruger.** I vores prøver på oplæst dansk og taler fra Folketinget var omkring hvert tiende ord forkert. Støj, dialekt, navne og folk langt fra mikrofonen giver flere fejl. "Lyt efter" finder kun en del af dem. Citér aldrig direkte fra udskriften.
- En linje uden tekst betyder, at der er lyd, som ikke blev forstået. Lyt, og skriv selv.
- **Ordliste:** Skriv navne og svære ord, ét på hver linje. Appen foreslår rettelser, som du godkender med et klik. Så bliver ordet rettet i hele udskriften. Listen bliver gemt i browseren.
- "Fjern øh og gentagelser" ændrer kun teksten og ikke lyden. Fjern krydset for at få det hele tilbage. Dine egne rettelser bliver stående.
- Linjer lige efter hinanden bliver til én sammenhængende optagelse. Springer du linjer over, bliver der klippet.
- Klip viser personen, mens teksten skifter. En ren lydfil kører videre hen over scenerne, og du vælger fotos til dem.
- Appen kan ikke kende forskel på dem, der taler. Vælg selv svarene, og udelad spørgsmålene.
- Udskriften bliver gemt i projektet og kan gemmes som tekstfil. Lyden kan højst vare 30 minutter.
- Laver du en engelsk udgave, bliver den danske lyd i scenerne, og du skriver selv den engelske tekst.

Talegenkendelsen er [ekko-v1-tiny](https://huggingface.co/RyeAI/ekko-v1-tiny), og tegnsætningen er [ekko-pnc](https://huggingface.co/RyeAI/ekko-pnc), begge fra RyeAI. De har egne vilkår, også fra CoRal og FTSpeech, som de er trænet på. Vilkårene fra CoRal kræver blandt andet, at maskinskabt indhold bliver mærket som maskinskabt, når det bliver delt. Det gælder ikke undertekster, I selv har gennemgået og rettet. Undertekster direkte fra maskinen skal mærkes. Læs vilkårene, før I bruger udskriften fast i redaktionen.

## To sprog

DA og EN øverst skifter appens sprog. Videoens sprog bliver valgt i panelet og styrer faste ord som "Foto:" og "Arkivfoto:". "Lav en engelsk udgave" beholder billeder og rækkefølge. Du skriver eller indsætter selv den nye tekst, og appen husker ikke begge udgaver på én gang. Gem derfor den første som projekt.

## Gem

- Det seneste arbejde bliver gemt i browseren på den computer, du bruger. Det forsvinder, hvis browserens data bliver slettet.
- "Gem projekt" gemmer alt i én fil med endelsen `.videoprojekt`. Det er din sikkerhedskopi. Den indeholder de originale filer med skjulte oplysninger som GPS, så del den kun med dem, der må få dem.
- Videoen og stillbilledet indeholder ikke skjulte oplysninger fra fotos.
- "Gem udseendet som min standard" husker farver, logo og kredit til nye videoer. Logoet ligger ikke i repoet.
- "Gem undertekster" giver en SRT-fil til YouTube, Facebook og andre.

## Begrænsninger

- Firefox og Safari er ikke testet. Appen laver en lille prøvefil før hver video og siger til, hvis browseren ikke kan.
- Rigtige klip fra iPhone og Android, HDR-klip og upload til sociale medier er ikke testet.
- På en telefon kan du rette tekst, men eksport derfra er ikke testet.
- Udskriften forstår kun dansk. En optagelse på knap fire minutter tog omkring 45 sekunder på en langsom testmaskine.
- Lange videoer tager tid. 90 sekunder med ti fotos og tre klip tog godt to minutter på en langsom testmaskine.

## Test

`python3 tests/test.py` kræver Playwright, Pillow, numpy, ffmpeg og Chrome. Den laver selv sine testfiler. Ligger modellerne til talegenkendelsen i en mappe sammen med `proeve.wav` og `proeve.txt`, prøver `TALE=mappe python3 tests/test.py` også den rigtige genkendelse.
