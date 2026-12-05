# PocketLab Voyager 2 – Integration in phyphox

**Version v0.9.8 – veröffentlicht am 04.12.2026.**

Das Projekt wurde von Alexander Vidoni im Rahmen einer Bachelorarbeit in Physik entwickelt. Es ermöglicht die direkte Verbindung des PocketLab Voyager 2 mit phyphox über Bluetooth Low Energy. Zehn auswählbare Messgruppen umfassen insgesamt 16 numerische Messkanäle und zehn zugehörige Zeitspalten im CSV-Export.

Projektseite: https://vidonialex.github.io/pocketlab-voyager2-phyphox/

## v0.9.8-Dateien und Anleitung

| Zugang | Sprache | Datei |
|---|---|---|
| Direkter Import | Deutsch | [Voyager2_v098_DE.phyphox](docs/experiments/Voyager2_v098_DE.phyphox) |
| Direkter Import | Deutsch/Englisch | [Voyager2_v098_DE_EN.phyphox](docs/experiments/Voyager2_v098_DE_EN.phyphox) |
| Offline-QR-Import, elf Codes | Deutsch | [Offline-Paket](docs/downloads/Voyager2_v098_Offline_QR_DE.zip) |
| Dauerhafter Online-QR-Code | Deutsch/Englisch | [Online-PNG](docs/qr/online_v098.png) |
| Betriebsanleitung | Deutsch, mit englischer Kurzreferenz | [PDF](docs/manual/v098/Betriebsanleitung_v098.pdf) · [LaTeX-Quelle](docs/manual/v098/betriebsanleitung_v098.tex) |

Der Online-QR-Code verweist auf die endgültige GitHub-Pages-Adresse der zweisprachigen Experimentdatei. [GitHub-Release v0.9.8](https://github.com/vidonialex/pocketlab-voyager2-phyphox/releases/tag/v0.9.8).

## Import und Messung

Benötigt werden Voyager 2, ein Android-Smartphone mit Bluetooth und phyphox. Die heruntergeladene Datei in phyphox öffnen. Für den Offline-Import das ZIP vorab entpacken und alle elf nummerierten v0.9.8-Codes scannen; Codes verschiedener Versionen nicht mischen. Die zweisprachige Datei richtet sich nach der effektiven App-Sprache, die DE-Datei bleibt deutsch.

1. Voyager 2 einschalten, Bluetooth aktivieren und bestehende Verbindungen mit PocketLab oder anderen Sensor-Apps trennen.
2. In phyphox verbinden und die gewünschten Messgrößen auswählen. Der Gerätename muss `PL Voyager 2` enthalten; [Gerätenamen und Nummerierung](docs/BLUETOOTH_GERAETENAMEN.md).
3. Zuerst oben rechts ▶ starten, danach „Messdaten STARTEN / START DATA“.
4. Werte und Diagramme unter „Bewegung / Motion“ und „Umgebung / Environment“ beobachten.
5. Zum Auswahlwechsel: STOP DATA → Auswahl anpassen → START DATA. Die phyphox-Aufzeichnung kann weiterlaufen.
6. Zum Beenden: STOP DATA → gegebenenfalls ausstehende Benachrichtigungen verarbeiten lassen → phyphox pausieren.
7. Über ⋮ → Daten exportieren → CSV speichern oder teilen. Das Papierkorb-Symbol erst nach erfolgreichem Export verwenden.

Alle vier Ansichten enthalten ausklappbare Hilfen. Nach einer Pause muss zuerst die phyphox-Aufzeichnung und anschließend die Messdatenübertragung wieder gestartet werden.

## Messgrößen und Grenzen

Beschleunigung (m/s²), Winkelgeschwindigkeit (rad/s) und Magnetfeld (µT) besitzen je drei Komponenten. Temperatursonde, interne Temperatur und Hitzeindex werden in °C, Luftdruck in hPa, relative Luftfeuchtigkeit in %, Beleuchtungsstärke in lx und IR-Entfernung in m angezeigt. Luftdruck wird als Pa exportiert.

Die Zeitstempel werden aus Bluetooth-Empfangszeitpunkten mit einem angenommenen konstanten Rekonstruktionsintervall von 0,05 s berechnet; es sind keine geräteinternen Erfassungszeitstempel. NaN ist kein Nullwert. Jede Messgruppe besitzt eine eigene Zeitspalte; gemeinsame CSV-Zeilennummern belegen keine gleichzeitige Erfassung.

Der IR-Graph zeigt 0–6 m. Negative Werte und Werte um 8,191 m bleiben unverändert erhalten; ihre Bedeutung ist ungeklärt. Der Initialisierungsfilter betrifft sechs Umgebungsgrößen. Bis zu acht BLE-Benachrichtigungen werden je Analysezyklus verarbeitet; weitere bleiben gepuffert. Verwerfungszähler messen softwareseitige Verwerfungen, keine Funkverluste.

Eine unabhängige Kalibrierung und quantitative Bestimmung der Messgenauigkeit wurden nicht durchgeführt. Bei Überlast können die Empfangspuffer wachsen; die Messwertcontainer speichern höchstens 12.000 Werte je Kanal. Die Langzeitstabilität und die Kompatibilität außerhalb der getesteten Android-Konfiguration wurden nicht systematisch untersucht.

## Abnahme und Prüfsummen

- [Android-Abnahme: 16/16 bestanden](docs/releases/v098/ANDROID_ABNAHME.md); temporärer und endgültiger Online-Import einschließlich Bluetooth-Messung bestanden.
- [Versionsmanifest](release_manifest_v098.json) und [SHA256SUMS](docs/releases/v098/SHA256SUMS.txt).
- [Releasebericht](docs/releases/v098/RELEASE_REPORT.md), [Releasehinweise](docs/releases/v098/RELEASE_NOTES.md) und [Veröffentlichungsplan](docs/releases/v098/PUBLICATION_PLAN.md).

Statische Prüfungen für den aktuellen Dokumentationsstand: `python scripts/check_v098.py --post-release-docs` und `python scripts/check_v098_help_translations.py`. Die QR-Decodierung wird separat mit `python scripts/check_v098_qr.py` geprüft (Pillow und zxing-cpp erforderlich). Die historischen SHA-256-Werte und der vollständige Release-Prüflauf ohne Zusatzoption beziehen sich auf den unveränderten `tag` `v0.9.8`. Die Skripte ersetzen keine Smartphone-Tests.

## Frühere Versionen

| Version | Deutsch | Deutsch/Englisch | Offline-Paket | Online-QR |
|---|---|---|---|---|
| v0.9.7 | [DE](docs/experiments/Voyager2_v097_DE.phyphox) | [DE/EN](docs/experiments/Voyager2_v097_DE_EN.phyphox) | [13 Codes](docs/downloads/Voyager2_v097_Offline_QR_DE.zip) | [PNG](docs/qr/online_v097.png) |
| v0.9.6 | [DE](docs/experiments/Voyager2_v096_DE.phyphox) | [DE/EN](docs/experiments/Voyager2_v096_DE_EN.phyphox) | [8 Codes](docs/downloads/Voyager2_v096_Offline_QR_DE.zip) | [PNG](docs/qr/online_v096.png) |
| v0.9.5 | [DE](docs/experiments/Voyager2_v095_DE.phyphox) | [DE/EN](docs/experiments/Voyager2_v095_DE_EN.phyphox) | [Paket](docs/downloads/Voyager2_v095_Offline_QR_DE.zip) | [PNG](docs/qr/online.png) |

Dateien, QR-Codes, altes `release_manifest.json`, `tags` und vorhandene Releases bleiben unverändert. Historische IR-Entwicklung: [Experiment 057](docs/IR_RANGEFINDER_057.md).

## Lizenz und Zitierung

Die eigenen Beiträge von Alexander Vidoni werden unter der **[PolyForm Noncommercial License 1.0.0](LICENSE)** angeboten: öffentlich verfügbarer Quellcode unter einer nichtkommerziellen Lizenz, keine OSI-konforme Open-Source-Software. Nichtkommerzielle Verwendung, Veränderung und Weitergabe sind nach den Lizenzbedingungen erlaubt. Schulen und Universitäten als Bildungsinstitutionen sowie öffentliche Forschungsorganisationen dürfen das Projekt unabhängig von der Finanzierung nutzen, einschließlich kostenpflichtiger Lehre durch solche Bildungsinstitutionen. Für andere Forschungseinrichtungen kommt insbesondere ein nichtkommerzieller Verwendungszweck in Betracht; kommerzielle Forschung ist nicht pauschal freigegeben.

Bei Weitergabe müssen der Lizenztext oder seine URL sowie der verpflichtende Copyright-Hinweis aus **[NOTICE](NOTICE)** mitgegeben und erhalten bleiben. Eine öffentliche Nennung bei jeder Nutzung oder eine besondere UI-Erhaltungspflicht wird nicht zusätzlich verlangt. Für kommerzielle Nutzungen außerhalb der erlaubten Zwecke ist eine gesonderte Berechtigung der jeweiligen Rechteinhaber erforderlich; Alexander Vidoni kann seine eigenen Beiträge separat kommerziell lizenzieren. Rechte an Beiträgen Dritter werden dadurch nicht eingeräumt.

Weitere Erläuterungen zu [Lizenzumfang, Herkunft und künftigen Beiträgen](docs/LIZENZ.md) sowie die [Zitiermetadaten](CITATION.cff) sind im Repository enthalten. Wissenschaftliche Zitierung wird empfohlen, ist keine zusätzliche Lizenzbedingung. Die Zitiermetadaten beschreiben v0.9.8 vom 04.12.2026.

PocketLab, Voyager 2 und phyphox sind Produkt- beziehungsweise Projektnamen der jeweiligen Rechteinhaber. Das Projekt ist unabhängig; es besteht keine offizielle Verbindung oder behauptete Zusammenarbeit mit PocketLab oder phyphox.
