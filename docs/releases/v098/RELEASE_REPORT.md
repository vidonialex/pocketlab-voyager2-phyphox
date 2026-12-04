# Releasebericht v0.9.8

Veröffentlichungsdatum: 2026-12-04. Die vollständige Veröffentlichung wurde vom Autor ausdrücklich freigegeben. Die 16/16-Android-Abnahme und die zusätzliche P01-Kontrolle des endgültigen Pages-QR-Codes einschließlich Bluetooth-Messung sind laut Autor bestanden. Codex führt die statischen, HTTPS- und Release-Asset-Prüfungen durch; es werden keine eigenen Hardwaretests behauptet.

## Herkunft und Integration

Freigegebener Releasebestand: `abae7c0c21912309f30d24649e93a3b67a3bdb42`. Basis des Integrationsbranches: `d5b1169237cd50ebeef85a7e69a7efe05a0142a6` (origin/main mit zwei bereits veröffentlichten v0.9.8-Dateien). Kontrollierter Merge ohne Konflikte. Die bereits veröffentlichten Dateien stimmen mit dem freigegebenen Bestand überein. Sämtliche nachstehend gelisteten Downloads bleiben bytegleich zum freigegebenen Commit; keine Regenerierung von Experimenten, QR-Codes, Offline-ZIP oder Anleitung.

Die finale Commit-ID ist der dereferenzierte Tag `v0.9.8^{commit}`. Der Tag wird erst nach bestandenem Pages-/Downloadcheck erstellt. Die vollständige Commit-ID, Tag-Objekt-ID und tatsächlichen Prüfresultate werden im Abschlussbericht nach Veröffentlichung ausgewiesen; eine Selbstreferenz der Commit-ID im eigenen Commit-Inhalt wird vermieden.

## Artefakte und SHA256

| Dateipfad ab Repositorywurzel | SHA256 |
|---|---|
| `docs/downloads/Voyager2_v098_Offline_QR_DE.zip` | `f2a017c4bf24285a317f1372b850213de32ddf4281b99490dddf6e071502d010` |
| `docs/experiments/Voyager2_v098_DE.phyphox` | `aad1d6417bfe0f2ecfd3fd6011029212d8ba2183b822565db3d10487b992e4a0` |
| `docs/experiments/Voyager2_v098_DE_EN.phyphox` | `8ef478ea6661fcac9cda4482a926108b73bcd94fabbd8c67f349cde7ccd14695` |
| `docs/manual/v098/Betriebsanleitung_v098.pdf` | `1f1838db920924a3e97f5c46d467b84467582d4d1021b8e2a0ca8f31541f1343` |
| `docs/manual/v098/PROVENIENZ.txt` | `2d054b7b29f4b7d4c10c1e394388b33d9fc7cf1c98e4e6723d95cb68769feee9` |
| `docs/manual/v098/betriebsanleitung_v098.tex` | `a515cebc8f5c052975aabf3628c301166963b7244999b713f962f4c4d1c45320` |
| `docs/qr/offline/v098/QR_01_von_11.png` | `9fa31ed85cb7455b0665d63cafb1cf6ad7b52aec3f311506c6a09d26f27c8cca` |
| `docs/qr/offline/v098/QR_02_von_11.png` | `aa08c0b8a5569e7500f3360ec596c8754845b084ce92cfa485cf2aa057e88bb0` |
| `docs/qr/offline/v098/QR_03_von_11.png` | `411df2becf816bfb7dc7b4462f89a68793bf243421dc306ac12b3064f4d22f0a` |
| `docs/qr/offline/v098/QR_04_von_11.png` | `dbc643f435302b91128657443742301328134e3a11d957fc161d864e56aa7f92` |
| `docs/qr/offline/v098/QR_05_von_11.png` | `3e9035c633987966b1ae44a0e9e18c3c2fbb107d27d165890957f623a70a29a6` |
| `docs/qr/offline/v098/QR_06_von_11.png` | `1a41330f0e7fb94ffae2c4b70b3892147114ae4906f86da0d61844ff2fc48306` |
| `docs/qr/offline/v098/QR_07_von_11.png` | `bd193adf1ecb760bd7ce575cb22f181a645bd1993c1b1050ba92a4862e020228` |
| `docs/qr/offline/v098/QR_08_von_11.png` | `1ae9babc72a42ac7d93fc1fab592a0989b3e73fad6bab03e165f0490ddd80ae9` |
| `docs/qr/offline/v098/QR_09_von_11.png` | `44589e523bb8200705b5cab1ae2880bf8cf38b0de971d54d9cef895cd73f1e4a` |
| `docs/qr/offline/v098/QR_10_von_11.png` | `253f6e2912eef83ffd0334b8e8b6d9d290b8922ef1d94ab7676f0cd4c48e69eb` |
| `docs/qr/offline/v098/QR_11_von_11.png` | `334c19494706e65d61da5153e3dc01acbbb5afa2eb2a80e26c15a891990314c4` |
| `docs/qr/online_v098.png` | `d21fcb9bc83102e1a79080370d871be0dfaa750b57c2d46c15bf3bd8e3d7c8b0` |

Das aktuelle `release_manifest_v098.json` dokumentiert Status, Datum, 16/16-Abnahme und P01 sowie alle kuratierten Quelldateien. `SHA256SUMS.txt` enthält zusätzlich die Prüfsumme des Versionsmanifests. Die eigene Prüfsumme der Checksum-Datei wird im abschließenden Bericht und über das Release-Asset-Digest dokumentiert. Das alte `release_manifest.json` bleibt unverändert.

## Prüfungen

Der technische Prüfumfang umfasst beide XML-Dateien, sämtliche 1.024 Sensorkombinationen je Sprachdatei, 26 CSV-Spalten und Einheiten, alle 89 englischen Hilfeabsätze mit trim-festen Absatzabständen, BLE und Messlogik, Copyright, elf vollständig decodierte Offline-Segmente, CRC32 und ZIP-Byteidentität, dauerhafte Online-QR-Adresse sowie lokale Verweise und Anleitung. Alle älteren Releaseprüfungen und 40 historischen SHA256-Prüfungen bleiben erhalten. Die 14 negativen Hilfe-Regressionstests bleiben aktiv.

Die zwei korrigierten englischen Probleme sind abgeschlossen: passende normalisierte original-Schlüssel für Android sowie geschützte Hilfeumbrüche beziehungsweise neun sichtbarkeitsgebundene Hilfeabstände ohne zusätzliche Abstände an gemeinsam genutzten Diagrammbeschriftungen. Keine Änderung der freigegebenen Formulierungen oder Messlogik.

Vor dem Push müssen sämtliche Tests bestehen. Nach dem Push werden alle Pages-Downloads erneut bytegenau gegen den freigegebenen Bestand und das aktuelle Manifest geprüft. Erst danach folgen Tag und öffentlicher GitHub-Release; anschließend werden die sechs Assets erneut heruntergeladen und gehasht. Exakte Ergebnisse und Abruflisten stehen im Abschlussbericht.

## Öffentliche Ziele

- [GitHub-Release](https://github.com/vidonialex/pocketlab-voyager2-phyphox/releases/tag/v0.9.8)
- [Projektseite](https://vidonialex.github.io/pocketlab-voyager2-phyphox/)
- [Deutsch](https://vidonialex.github.io/pocketlab-voyager2-phyphox/experiments/Voyager2_v098_DE.phyphox)
- [Deutsch/Englisch: unverändertes endgültiges Online-QR-Ziel](https://vidonialex.github.io/pocketlab-voyager2-phyphox/experiments/Voyager2_v098_DE_EN.phyphox)
- [Online-QR-PNG](https://vidonialex.github.io/pocketlab-voyager2-phyphox/qr/online_v098.png)
- [Offline-Paket mit elf Codes](https://vidonialex.github.io/pocketlab-voyager2-phyphox/downloads/Voyager2_v098_Offline_QR_DE.zip)
- [Betriebsanleitung](https://vidonialex.github.io/pocketlab-voyager2-phyphox/manual/v098/Betriebsanleitung_v098.pdf)
- [Prüfsummen](https://vidonialex.github.io/pocketlab-voyager2-phyphox/releases/v098/SHA256SUMS.txt)

Die sechs Release-Assets sind die beiden Experimentdateien, das Offline-ZIP, online_v098.png, Betriebsanleitung_v098.pdf und SHA256SUMS.txt. Die elf einzelnen Offline-PNGs sind zusätzlich über die Projektseite erreichbar.

## Erhalt und Grenzen

Versionen v0.9.5, v0.9.6 und v0.9.7 einschließlich Artefakten, Prüfsummen, Tags und vorhandenen Releases bleiben unverändert. Lokale Kandidaten-/Extraktionsverzeichnisse und temporäre Arbeitsdateien werden nicht übernommen. Die expliziten Prüffixtures sind Teil der reproduzierbaren Tests. Der temporäre Branch test-v098-online-qr bleibt erhalten.

main.tex, Bachelorarbeit und Inhalt der freigegebenen Anleitung werden nicht verändert. Keine unabhängige Kalibrierung, quantitative Messgenauigkeit oder systematische Langzeitstabilität wird aus der Funktionsabnahme abgeleitet. Die ursprünglichen Hinweise im unverändert übernommenen Offline-ZIP dokumentieren dessen Vorbereitungsstand; der aktuelle Abnahme- und Veröffentlichungsstand steht in Manifest und Android-Abnahmebericht.
