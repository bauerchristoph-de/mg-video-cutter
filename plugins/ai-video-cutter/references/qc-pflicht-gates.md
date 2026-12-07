# Pflicht-QC-Gates (aus 40+ Reels Feedback, Oliver Geisselhart, Dez 2026)

Diese Pruefungen laufen AUTOMATISCH vor jeder Lieferung (scripts/qc/qcgate.py). Ein FAIL blockiert die Lieferung, WARN wird im Bericht genannt.

## 1. Satzgrenzen Anfang UND Ende (haeufigster Fehler)
- Erstes Wort des Reels = echter Satzanfang (Wort davor im Transkript endet auf . ? !). Sonst Start auf den naechsten Satzanfang verschieben oder verwerfen.
- Letztes Wort = echtes Satzende, danach maximal ca. 0,3-0,5 s Ausklang. Kein angefangener Folgesatz, keine Silbe davon hoerbar.
- Wortliste der ersten und letzten ca. 8 Woerter im QC-Bericht ausgeben.

## 2. Ton an Schnittstellen (hoechste Prioritaet)
- Schnitt nie im Wort: Schnittpunkt am RMS-Minimum in einer Sprechpause, zusaetzlich gegen Wortgrenzen pruefen. Whisper-Wortzeiten sind unscharf (Wortenden werden gedehnt): nur korrigieren, wenn der Pegel am Schnitt echte Sprache zeigt (> 30 % des lokalen 85. Perzentils), sonst ist es eine Pause. Startpunkte nach vorne (vor das Wort), Endpunkte nach hinten (hinter das Wort) verschieben.
- Kurzer Crossfade (ca. 6 ms) an jedem Schnitt; Pegelsprung < 10 dB zwischen Sprachpegeln, kein Aussetzer, kein Knackser.
- Wenige, lange Passagen statt vieler Schnitte.

## 3. Story-Check vor dem Bau
- Kernaussage in einem Satz formulieren. Hat die Passage Einstieg, Entwicklung, Schluss? Wenn nicht: nicht bauen, verwerfen.
- Passagen ohne Kontext aus dem Webinar verstehen nur Insider: nicht bauen.
- Abschweifungen und Namens-Einschuebe satzgenau entfernen (Segment kuerzen UND Woerter droppen), Zeiten danach verschieben, Sync pruefen.

## 4. Hook
- Der Hook-Satz darf nicht in den ersten ca. 20 s des Hauptteils nochmals vorkommen (Hook weglassen oder anderen Satz waehlen).
- Hook beginnt auf einem Satzanfang, erstes Wort vollstaendig.

## 5. Bild
- Person im Bild: in jeder Handy-Passage muss die sprechende Person sichtbar sein (Gesichtserkennung auf Stichproben). Zeigt das Bild nur Stuhl/Raum: nicht bauen.
- Elemente nie nur wenige Frames sichtbar (Mindestdauer 1,0-1,5 s), nichts ueber Kartenraender hinaus, Karten nie unter Untertiteln/Balken.
- Headline und Karten: Bounding-Box jeder Zeile komplett im Bild mit Sicherheitsrand (mind. 60 px je Seite); Schrift automatisch verkleinern. Headline aus der Kernaussage ableiten, keine Schlagwort-Ketten.
- Eingebackene Alt-Grafiken (Headline, Untertitel, Karten aus alten Renderings) duerfen nie uebernommen werden: Segmente aus Alt-Reels auf eingebackenen Text pruefen, sonst durch saubere Quelle oder Engine-Panel ersetzen.

## 6. Text gegen Gesprochenes
- Untertitel und Karten Wort fuer Wort gegen das Gesprochene: Whisper-Verhoerer (z. B. "er" -> "Fuehrer") erkennen; ungewoehnliche, heikle Woerter, Namen und Zahlen immer pruefen. Karten muessen die Aussage wiedergeben, keine erfundenen Komposita. Im Zweifel Transkript gegen Audio abhoeren.
- Untertitel: alle Woerter einer Zeile auf einer Grundlinie (feste Referenz-String-Hoehe fuer Ober-/Unterlaengen und Umlaute).

## 7. Animation mit Mehrwert
- Genannte Marken, Medien (z. B. ZDF), Orte und Dinge im Transkript erkennen und passend einblenden; reine Textkarten sind der letzte Ausweg. Logos genannter Medien nur nach Rechte-Klaerung, sonst Wort-Karte.

## 8. Reihenfolge im Workflow
Transkript -> Story-Check -> Schnittplan -> Build -> qcgate (automatisch) -> Frame-Strips -> Lieferung. FAILs werden behoben und neu gebaut, nie durchgewunken.
