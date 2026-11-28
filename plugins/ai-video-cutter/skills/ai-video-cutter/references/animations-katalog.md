# Animations-Katalog (Engine `lib.html`) – 36 Grafikformen + 8 Layout-Modi

Stand 28.11.2026. Quelle: Muster aus ~170 gesichteten Reels (Hormozi 86, Gary Vee 50, Ava/@personalbrandlaunch 33). Es wurden nur Muster übernommen, nie Farben, Figuren oder Texte. Jede Form illustriert, was gerade gesagt wird (Leitprinzip: Grafik = Beleg für die Aussage, kein Schmuck).

## Technik
- Eine HTML-Datei (`animations-engine/lib.html`), Panel 1080x760, eigene Easings, kein GSAP. Aufruf `lib.html?p=<JSON>`; `setT(t)` rendert Sekunde t. Rendern: Playwright, 30 fps Screenshots, ffmpeg libx264 yuv420p (`animations-engine/rl.py` + `demo.json`).
- `*Wort*` im Text = Akzentfarbe. Theme per `P.theme` oder `P.vars` (CSS-Variablen --bg, --acc, --hl, --glow). Neues CI = neuer Eintrag in `THEMES`.
- Schrift Montserrat lokal per @font-face: `npm pack @fontsource/montserrat`, die Dateien `montserrat-latin-{500,600,700,800,900}-normal.woff2` nach `fonts/` legen.
- Fehlerquellen, die schon passiert sind: Text zu breit (Schriftgröße nach Länge wählen), Leerzeichen vor `<span>` in Flex-Containern (Text in eigenes `<div>` packen), `%` in URL-Parametern (nicht doppelt dekodieren).

## Formen 1–19 (Basis)
steps, counter, multiply, bars, versus, checklist, quote, timeline, funnel, ring, strike, statgrid, chat, doc, levels, week, tweet, lowerthird, notecard. Parameter siehe `demo.json`.

## Formen 20–36 (neu)
| # | Typ | Aussage / Einsatz | Wichtige Parameter |
|---|---|---|---|
| 20 | stepchip | "Schritt/Level n" mit Fortschrittspunkten | label, index, total, title |
| 21 | timer | Tempo, Knappheit, "unter einer Minute" | from, to, span, sub, label |
| 22 | tag | ein Schlüsselwort als Chip | text, top, size |
| 23 | qbox | Zitat/Publikumsfrage + Zahl darunter | text, sub, sub2 |
| 24 | headline | Kernaussage in den ersten Sekunden, Wort wird markiert | text mit *Wort*, top |
| 25 | pyramid | Hierarchie, Priorität | items (oben zuerst) |
| 26 | compare | damals/heute, vorher/nachher mit Stempel | a{stamp,big,sub}, b{...}, caption |
| 27 | table | Planungs-Matrix, Zellen füllen sich | cols, rows[[Name,[0/1..]]] |
| 28 | mosaic | Kachel-Raster (Bausteine, Beispiele) | items, cols |
| 29 | hero | ein Wort riesig, Zeile davor/danach | pre, word, post |
| 30 | dayline | Tagesablauf mit Uhrzeiten | items[[Zeit,Text]] |
| 31 | pricepop | Preis/Zahl ist die Aussage, Wackler | text, sub, size |
| 32 | curves | Erwartung vs. Realität (Kurven zeichnen sich) | a, b |
| 33 | dialog | Einwand-Gespräch mit Avataren | items[[0/1,Text,Kürzel]] |
| 34 | pip | Quellen-/Beleg-Fenster mit Browserleiste | url, lines, hot |
| 35 | progress | Fortschritt/Anteil als Balken | label, value |
| 36 | redact | Dokument mit Schwärzungen, eine Zeile offen | title, lines, open |

## Layout-Modi (Komposition, nicht Engine-Typ)
Wie eine Grafik zur Person gestellt wird. Entscheidung nach Inhalt, nicht nach Reihenfolge.
1. **Perspektivwechsel + dunkle Unterhälfte** (unser Standard): Sprecher bleibt oben, untere Hälfte dunkel/leer, Grafik füllt sie. Ruhig, lesbar.
2. **Grafik über der Person im Raum** (Ava): Person bleibt in der unteren Bildhälfte, Grafik hängt im freien Raum darüber. Nur wenn über dem Kopf wirklich Platz ist.
3. **Header-Streifen + Video-Band** (Gary Vee): Kernaussage als Streifen oben auf Schwarz, Video als Band darunter. Gut für den Hook in den ersten 3 s.
4. **Karten-Video auf Schwarz**: Video in abgerundeter Karte, Text darüber/darunter. Für Zitate, Archivmaterial.
5. **Hintergrund-Cutout**: Person freigestellt, dahinter läuft ein zweites Video oder eine Szene. Braucht saubere Freistellung, sonst weglassen.
6. **Vertikaler Split**: zwei Clips oben/unten mit Zeile dazwischen (Reaktion, Gegenüberstellung).
7. **Split mit farbigen Rahmen** (damals/heute): zwei Panels, Stempel mit Jahr, Label darunter (Typ compare).
8. **Vollbild-Grafik** (Skizze/Karte/Matrix): Person verschwindet kurz, max. 3–5 s.

## Muster über alle Kanäle
1. Grafik erscheint exakt auf dem gesprochenen Stichwort und geht, wenn der Gedanke endet.
2. Pro Moment ein Gedanke, eine Bewegung, ein Akzent.
3. Zahlen sind groß und werden hochgezählt oder gestempelt; Kontext klein darunter.
4. Wort-für-Wort-Untertitel bleiben sichtbar; Grafiken sitzen außerhalb der Untertitelzone.
5. Listen und Matrizen bauen sich Zeile für Zeile auf.
6. Ein Prop (Timer, Dokument, Browserfenster) wirkt als Beleg stärker als ein Textsatz.
7. Rahmen/Stempel (Jahr, Label) geben Zeitkontext, ohne zu sprechen.
8. Eine Akzentfarbe = "das Wichtige"; die Gegenseite wird grau, nicht bunt.
9. Kontrast durch Größe (ein Wort riesig, Rest klein) statt durch zusätzliche Farben.
10. Archiv-/Fremdmaterial bekommt Rahmen oder Vignette.
11. Die ersten Sekunden brauchen Headline-Karte oder Hook-Wort; danach Rhythmus aus kurzen Einblendungen.

## Nicht übernommen
Farben fremder Marken, gezeichnete Figuren, Logos, Sticker. Übernommen werden nur Struktur, Timing-Logik und Einsatzregeln.
