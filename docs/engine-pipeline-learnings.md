# HTML-Animations-Engine: Pipeline-Learnings (Stand 30.11.2026)

Gilt für die OG-Reel-Serie (Oliver Geisselhart). Engine: `lib.html` (37 Szenentypen, Panel 1080x760), Pipeline `rx.py` / `rxspec.py` / `rxrun.sh`.

## Ablauf pro Reel
1. Schnitt auf dem Gerät: `cutreel.sh NAME START DUR` (bei >60 s `timeout_ms` bis 178000). Dauer mit ffprobe prüfen.
2. Dateien stagen: `phone.mp4`, `phone_audio.wav`, alte Final-Version (liefert Zoom-/W-Material).
3. `prep.py NAME START DUR "<alte Final>" "Hook1|Hook2"`.
4. `words.json`, `cfg.json`, `panels_def.py` anpassen, dann `rxspec.py`, dann Render im Hintergrund: `(setsid nohup bash rxrun.sh NAME OUT.mp4 > /tmp/NAME.log 2>&1 &)`.
5. QC: Freeze 0, LUFS -14 ±0,5, Peak <= -1,3 dB, Contact-Sheet-Frame-Check.
6. Lieferung: Datei nach `/mnt/user-data/outputs/`, `SendUserFile`, dann `device_commit_files` mit `{"files":[{"fileUuid":…,"devicePath":"…"}]}` (Key-Namen exakt so).
7. Aufräumen: `shots`, `panel_*`, `video.mp4`, `old.mp4`, `phone.mp4`, `mix_raw.wav`, `audio.wav` löschen (`find … -exec rm -rf {} +`; `rm` mit Shell-Variablen wird blockiert). Plattenplatz regelmäßig prüfen.

## Harte Regeln (jede hat einen realen Fehler gefangen)
- **Shot-Namen nur Kleinbuchstaben + Ziffern.** `rxrun.sh` zählt per `grep -c "^[a-z0-9]* [HAW] "`; Großbuchstaben werden nicht gerendert, der Concat bricht.
- **Ein Panel pro Shot-Name.** Beim Umbenennen/Teilen die OVR-Keys (Shot vor einem W-Shot) und WMAP mitziehen.
- **Zoom-(W)-Material gibt es nur dort, wo die alte Final-Version es hatte.** Darüber hinaus A-Shots aus dem Handymaterial. Das W-Panel darf nie leer sein.
- **`checklist` ist bis zum ersten Haken leer** → auf W-Shots nur mit Haken direkt am Shot-Anfang verwenden.
- **`notecard`: kurze Items, kurzer Titel**, sonst Umbruch und Abschneiden. `hot:[idx]` hebt eine Zeile hervor.
- **`*Wort*`-Akzent nur in qbox, checklist, steps, hero, versus, compare** (nicht tag, timeline). Pro Text genau ein Akzent, schließendes `*` zuletzt. Ein verirrtes `*` im Hook erscheint sichtbar im Video.
- **`qbox` setzt Anführungszeichen selbst.** `ring` kollidiert auf A-Shots mit Gesichtern.
- **Hook: 2 Zeilen, je <= ca. 28 Zeichen bei HSIZE 74** (HSIZE 64–76 nach Länge). Korrektur: `cfg.json` HOOK ändern, `FORCE=1 python3 rx.py shot 0`, `python3 rx.py final OUT.mp4`.
- **`wt(sub, after)`** liefert das erste Wort mit `sub` und `start >= after-0.01`; `after` knapp unter den Wortstart setzen.
- **`words.json` = `[start,end,text]`.** `rx.py` hängt Tokens mit `-` / `.0` an das vorige Wort an; andere Zahlen-Tokens ('15', '.1', '.2017,') manuell mergen.
- **Kurze Clips + loudnorm:** nach `rx.py final` `ffmpeg -i audio.wav -af "volume=1.8dB,alimiter=limit=0.84:level=false" a2.wav`, dann Remux mit `-c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart`.
- **Einzel-Shot neu rendern:** `rm -rf ../NAME/panel_*; python3 rxspec.py; FORCE=1 python3 rx.py shot <idx>; python3 rx.py final OUT.mp4`.
- **Kein Warte-Loop mit `pgrep -f`**, der sich selbst findet. Stattdessen `sleep` + `tail` des Logs.

## Untertitel-Regeln
- Whisper-Unsinn korrigieren oder die unklare Stelle weglassen, nie raten oder erfinden.
- Vulgäres weglassen. Lange Untertitel-Pausen sind akzeptiert, wenn das Material unverständlich ist.

## Animations-Regeln
- Pro Block eine andere Grafikform, passend zu den gesprochenen Worten. Nicht dieselben 3–4 Formen wiederholen.
- Weniger und schlankere Grafiken. Jede Grafikaussage muss Oli gesagt haben.
- Nie Olis Original-PowerPoint-Folie verwenden.
- Stil: Akzent #FF6600, Hintergrund #0b0b10, Montserrat.

## Karussell-Generator (`kar/slides.py`)
Playwright, 1080x1350, Montserrat, dunkler Look, blaues Badge MIT Name „Oliver Geisselhart", du-Ansprache, Wochenend-Posts ohne CTA. Fotos: kein Blick nach unten, keine abgeschnittenen/verzerrten Gesichter (vor dem Export prüfen).

## Ordner-Regel (Pilot-Reels)
`01_PLANBAR-ABGENOMMEN` nur Abgenommenes · `02_EINGEPLANT` + `03_VEROEFFENTLICHT` gehören zusammen · `04_ZU-UEBERPRUEFEN` nur neue Versionen zur Prüfung · Alt-Versionen nach `_ARCHIV`. Nichts wird gelöscht. Abgenommene Dateien nie überschreiben, Korrekturen unter neuem Namen in 04.

## Offene Hygiene
Cloudflare-Hilfsvideos nach der Veröffentlichung löschen (A02 erledigt am 30.11.2026). YouTube Shorts über Chrome hochladen.
