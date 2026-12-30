# Dokumentation: Video-værksted 1.2

[In English](documentation.md)

Åbn `index.html` i Chrome eller Edge på en computer. Mappen `lib` skal ligge ved siden af. Appen virker uden net.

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

## Tekstens udseende

Der er fire tekststile: Kasse med kant, Linje for linje, Hvid tekst uden kasse og Farvet kasse. Stil og tekststørrelse (70-140 %) gælder hele videoen. Er teksten lang, bliver den gjort mindre, så den ikke bliver skåret af.

## Fotos og klip

- Fotos: JPG, PNG og WebP. HEIC virker kun, hvis browseren kan læse det. Klip: MP4, MOV og WebM. Kan et klip ikke læses, så gem det som MP4 med H.264.
- Klik eller træk i billedet for at flytte rammen, og brug "Zoom" for at beskære tættere. Efter et klik kan du også zoome med musehjulet eller med + og -. Hvert format husker sin egen beskæring.
- Et foto eller klip kan bruges i flere scener. Vælg det under "Brug et billede eller klip fra videoen igen", eller tryk "Ny scene med samme billede". Kreditten er fælles, men hver scene har sin egen beskæring og bevægelse.
- "Vis hele billedet" beskærer ikke, men lægger billedet på en sløret eller ensfarvet bund.
- **Klip over flere scener:** Tryk "Ny scene, hvor klippet fortsætter". Billede og lyd løber videre uden hul, mens teksten skifter. Fylder scenen allerede hele klippet, bliver den delt i to. Varigheden kan rettes i hver scene.
- SVG-grafik fra søsterværktøjerne kan bruges som billede og bliver vist hel.
- Er klippet kortere end scenen, bliver sidste billede stående.

## Lyd

- Tavshed før og efter speaken bliver skåret fra, og lydstyrken bliver gjort ens fra scene til scene.
- Lyden fra et klip bliver dæmpet, når scenen har speak. Musik bliver dæmpet under begge dele.
- Der følger ingen musik med. Brug kun musik, I har ret til at bruge i video på nettet.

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
- Lange videoer tager tid. 90 sekunder med ti fotos og tre klip tog godt to minutter på en langsom testmaskine.

## Test

`python3 tests/test.py` kræver Playwright, Pillow, numpy, ffmpeg og Chrome. Den laver selv sine testfiler.
