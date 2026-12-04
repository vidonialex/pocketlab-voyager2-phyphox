# Android-Abnahme v0.9.8 – 16/16 bestanden

Stand: 2026-12-04. Quelle: ausdrückliche Rückmeldung des Autors in diesem Auftrag. Der Autor bestätigt die vollständige Android-Abnahme beider finalen Experimentdateien einschließlich englischer Übersetzungszuordnung, Absatzabständen und Online-QR-Import. Codex hat diese Hardwaretests nicht selbst durchgeführt.

Gerät/Android-Version: ______ · phyphox-Version: ______ · Voyager-Gerätename: ______
Datum/Prüfer: ______ · Datei-SHA256 gemäß release_manifest_v098.json: ______

| Nr. | Praktischer Test | Ergebnis | Beobachtung/Nachweis |
|---|---|---|---|
| 1 | Beide v0.9.8-Dateien direkt in phyphox importieren | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 2 | Alle vier Tabs auf Deutsch visuell prüfen | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 3 | DE/EN-Version auf Englisch visuell prüfen | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 4 | Absatzabstände und alle ausklappbaren Hilfen prüfen | bestanden | Autor bestätigt finale englische Übersetzungen und Absatzabstände nach beiden Korrekturen. |
| 5 | Copyright: Position, Zentrierung, Schriftgröße, Zeilenumbruch | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 6 | Bluetooth-Verbindung mit passend benanntem Voyager 2 | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 7 | Startreihenfolge ▶ → Messdaten STARTEN | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 8 | Bewegung und Umgebung messen, einschließlich Sonde, Licht und IR | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 9 | Sensorauswahl bei laufender phyphox-Aufzeichnung wechseln | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 10 | STOP DATA → ausstehende Benachrichtigungen verarbeiten → phyphox pausieren | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 11 | Nach Pause mit ▶ → START DATA fortsetzen | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 12 | Nach Bluetooth-Unterbrechung wiederverbinden | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 13 | CSV: 26 Spalten, DE/EN-Bezeichnungen, Einheiten, unveränderte Messwerte | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 14 | Diagnoseanzeigen einschließlich wartender/verworfener Benachrichtigungen | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 15 | Alle 11 neuen Offline-Codes importieren, anschließend messen | bestanden | Autor bestätigt abgeschlossene finale v0.9.8-Abnahme. |
| 16 | Online-QR-Import über temporären HTTPS-Testbranch und anschließende Messung | bestanden | Autor bestätigt Online-QR-Import des unveränderten DE/EN-Finalstands über test-v098-online-qr. |


## Identität der freigegebenen Dateien

- DE SHA256: `aad1d6417bfe0f2ecfd3fd6011029212d8ba2183b822565db3d10487b992e4a0`
- DE/EN SHA256: `8ef478ea6661fcac9cda4482a926108b73bcd94fabbd8c67f349cde7ccd14695`
- Temporärer Online-Testbranch: `test-v098-online-qr`, Commit `8ea430c0e99f3766a3eb1bae7af33c20006d70a5`.
- Tatsächlich getestete Online-Adresse: https://raw.githubusercontent.com/vidonialex/pocketlab-voyager2-phyphox/test-v098-online-qr/docs/candidates/v098/online/Voyager2_v098_DE_EN.phyphox
- Die finale DE/EN-Datei ist bytegleich zur temporär bereitgestellten und heruntergeladenen Datei. Die elf Offline-PNGs, der innere Payload und die deutsche Datei sind unverändert.

## Abgeschlossene Korrekturen

1. Übersetzungsschlüssel: führende Umbrüche aus den original-Schlüsseln entfernt; Android-Lookup nach Java trim trifft alle 89 freigegebenen Hilfetexte.
2. Absatzabstände: geschütztes Leerzeichen U+00A0 vor Zeilenumbrüchen bei 80 Absätzen; neun gezielt sichtbarkeitsgebundene Hilfeabstände bei gemeinsam genutzten Überschriften. Formulierungen und Messlogik unverändert. Autor bestätigt die Darstellung auf Android.

## Zusätzliche Veröffentlichungskontrolle P01 – bestanden

Die ursprüngliche 16/16-Abnahme umfasst den temporären Raw-GitHub-Online-Import. Zusätzlich bestätigt der Autor im vollständigen Releaseauftrag den erfolgreichen Import des endgültigen Online-QR-Codes über GitHub Pages einschließlich anschließender Bluetooth-Messung. P01 ist damit bestanden.

Endgültige Adresse: `https://vidonialex.github.io/pocketlab-voyager2-phyphox/experiments/Voyager2_v098_DE_EN.phyphox`.

Die Datei wurde mit SHA256 `8ef478ea6661fcac9cda4482a926108b73bcd94fabbd8c67f349cde7ccd14695` bereitgestellt; der endgültige QR-Code mit SHA256 `d21fcb9bc83102e1a79080370d871be0dfaa750b57c2d46c15bf3bd8e3d7c8b0`. Diese Dateien bleiben bei der vollständigen Veröffentlichung unverändert. Quelle der Hardwareergebnisse ist die ausdrückliche Autor-Rückmeldung; Codex führt die ergänzenden statischen und HTTPS-Integritätsprüfungen durch.

Die genauen Telefon-, Android- und phyphox-Versionen sowie das tatsächliche Ausführungsdatum wurden nicht zusätzlich mitgeteilt; die Felder bleiben offen. 2026-12-04 ist der Dokumentationsstand.
