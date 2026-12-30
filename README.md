# Video-værksted

Webapp til korte nyhedsvideoer for journalister. Skriv et manuskript, sæt egne fotos og klip ind, indtal speak, og gem videoen som MP4. Alt sker i browseren, og intet bliver sendt til en server. Appen findes på dansk og engelsk.

- Appen: `index.html` (kræver mappen `lib`)
- [Dokumentation](dokumentation.md)

Søsterværktøj til [Kort-værksted](https://github.com/roberthendel-dk/maptool), [Tidslinje-værksted](https://github.com/roberthendel-dk/timeline-sj), [Blå bog-værksted](https://github.com/roberthendel-dk/blaabog-sj) og [Graf- og talværksted](https://github.com/roberthendel-dk/datadrys).

## In English

A web app for short news videos. Write a script, add your own photos and clips, record a voice-over, and save the video as MP4. Everything happens in the browser, and nothing is sent to a server. See the [documentation](documentation.md).

## Biblioteker / Libraries

`lib/` indeholder [Mediabunny](https://github.com/Vanilagy/mediabunny) og `@mediabunny/aac-encoder` 1.66.8, uændrede, under MPL-2.0. AAC-delen er bygget på FFmpeg under LGPL-2.1. Licenserne ligger i `lib/`.
