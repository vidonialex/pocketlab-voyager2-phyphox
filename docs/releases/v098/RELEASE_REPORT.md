# Releasebericht v0.9.8 – lokaler Freigabestand

Stand: 2026-12-04. Branch `dev/copyright-info-098`. Status: lokal vorbereitet, **nicht veröffentlicht**. Der Autor bestätigt 16/16 Android-Abnahmetests. Die spätere Kontrolle P01 des dauerhaften Pages-Links steht aus.

## Identifikation des finalen Standes

Die beiden Dateien unter `docs/experiments/` wurden unverändert aus dem Android-abgenommenen Arbeitsstand übernommen. Die DE/EN-SHA256 stimmt mit der Datei aus dem temporären Online-Testbranch (Commit `8ea430c0e99f3766a3eb1bae7af33c20006d70a5`) und dem damals anonym abgerufenen HTTPS-Inhalt überein. Das bestandene Test-16-Ergebnis wird durch den Autor bestätigt. Die Datei enthält beide bereits erfolgreich nachgetesteten Korrekturen: Android-kompatible Übersetzungsschlüssel und trim-feste englische Hilfeabstände. Keine Änderung an Formulierungen, Messlogik, BLE, CSV, Messdiagrammen oder Copyright.

Die genaue lokale Release-Commit-ID ist die Git-Revision, welche diesen Bericht enthält (`git log -1 --format=%H -- docs/releases/v098/RELEASE_REPORT.md`). Nach dem Commit wird die vollständige ID zusätzlich im Abschlussbericht an den Autor sowie im lokalen TESTBERICHT.txt außerhalb des Repositorys ausgewiesen. Dadurch entsteht keine Selbstreferenz einer Commit-ID im eigenen Commit-Inhalt.

## Finaler Artefaktbestand und SHA256

| Dateipfad ab Repositorywurzel | SHA256 |
|---|---|
| `docs/downloads/Voyager2_v098_Offline_QR_DE.zip` | `f2a017c4bf24285a317f1372b850213de32ddf4281b99490dddf6e071502d010` |
| `docs/experiments/Voyager2_v098_DE.phyphox` | `aad1d6417bfe0f2ecfd3fd6011029212d8ba2183b822565db3d10487b992e4a0` |
| `docs/experiments/Voyager2_v098_DE_EN.phyphox` | `8ef478ea6661fcac9cda4482a926108b73bcd94fabbd8c67f349cde7ccd14695` |
| `docs/manual/v098/Betriebsanleitung_v098.pdf` | `1f1838db920924a3e97f5c46d467b84467582d4d1021b8e2a0ca8f31541f1343` |
| `docs/manual/v098/betriebsanleitung_v098.tex` | `a515cebc8f5c052975aabf3628c301166963b7244999b713f962f4c4d1c45320` |
| `docs/manual/v098/PROVENIENZ.txt` | `2d054b7b29f4b7d4c10c1e394388b33d9fc7cf1c98e4e6723d95cb68769feee9` |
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
| `docs/releases/v098/Voyager2_v098_DE_offline.phyphox.zip` | `7fd33db264223ab36f7e9d81b18af80362ac773e0e41717d6351fd6e1fd50dc6` |

Alle weiteren kuratierten Quelldateien, Prüfer und Berichte sind im neuen `release_manifest_v098.json` gehasht. `docs/releases/v098/SHA256SUMS.txt` enthält zusätzlich die Prüfsumme des Manifests. Das alte `release_manifest.json` bleibt unverändert auf v0.9.7.

## Abnahme und Verifikation

- [Android-Abnahmebericht](ANDROID_ABNAHME.md): 16/16 bestanden, gemäß ausdrücklicher Autor-Rückmeldung. Keine eigenen Hardwaretests durch Codex behauptet.
- Alle bisherigen statischen Prüfungen nochmals ausgeführt: ältere v0.9.6-/v0.9.7-Prüfungen samt 40 historischen SHA256-Prüfungen; 1.024 Sensorkombinationen je v0.9.8-Sprachdatei; XML, technische Struktur, BLE, Kanalmasken und Indizes, 26 CSV-Spalten und Copyright.
- Unabhängiger Regressionstest: alle 89 freigegebenen Hilfeabsätze, Übersetzungszuordnung, Absatzabstände nach Java trim und 14 negative Kontrollen. Die Android-Darstellung beider Korrekturen wurde anschließend durch den Autor abgenommen.
- Elf Offline-PNGs vollständig decodiert, Header/Index/Anzahl und CRC32 `700eea31` geprüft; rekonstruierter ZIP-Payload und enthaltene deutsche Datei identisch. Keine Übernahme einer historischen Segmentzahl ohne Payloadprüfung.
- Dauerhafter Online-QR-Code decodiert exakt zur geplanten Pages-Adresse; kein Erfolg eines noch nicht durchgeführten dauerhaften Online-Imports behauptet.
- Die finale DE/EN-Datei stimmt mit dem temporären Online-Teststand überein. Die deutsche Datei, alle elf PNGs, der innere Payload und die freigegebene Anleitung sind gegenüber dem geprüften lokalen Ausgangszustand bytegleich.
- Das äußere Offline-Download-ZIP wurde mit aktuellen Hinweisen sowie unveränderten LICENSE/NOTICE neu gepackt. Darin enthaltene Experimentdatei, PNGs und innerer phyphox-Payload bleiben bytegleich. Die reine Verpackungsänderung ist im Manifest und durch ZIP-/Dateivergleiche abgesichert.
- README, beide v0.9.8-QR-Verfahren, alle lokalen Seitenverweise und die v0.9.8- sowie historischen Viewerpfade sind geprüft. Die lokale Projektseite führt v0.9.8 vor dem eingeklappten v0.9.7-Archiv.
- Ein sauberer Prüfbestand aus HEAD plus ausschließlich den 35 kuratierten Commitpfaden besteht alle Prüfungen ohne lokale Kandidaten-/Extraktionsverzeichnisse. Eine optische Browserkontrolle war wegen nicht verfügbarem Browserhost nicht möglich; die Projektseite wurde strukturell und hinsichtlich ihrer Dateiverweise/Viewerpfade geprüft.

## Frühere Versionen und ausgeschlossene Arbeitsdateien

Die bisherigen v0.9.5-, v0.9.6- und v0.9.7-Experimente, QR-PNGs, ZIPs, Manifestdateien und Tags bleiben unverändert. Kein Schreibzugriff auf bestehende GitHub Releases. Der komplette historische Artefaktbestand wird gegen den Ausgangszustand beziehungsweise das bestehende Manifest geprüft.

Die rohen früheren v0.9.8-Ausgangsdateien und der freigegebene Textauftrag werden ausschließlich als explizite Prüffixtures unter `scripts/fixtures/v098/` übernommen. Sie sind keine Downloadkandidaten und keine temporären Online-Testdateien. Alle Tests funktionieren aus einem sauberen Checkout ohne lokale Kandidatenverzeichnisse.

Nicht in den Release-Commit übernommen: `docs/candidates/` mit Entwicklungsständen und Zwischenberichten, `thesis_knowledge_extraction/`, lokale `.codex-tmp`-Arbeitsverzeichnisse, der temporäre Test-Worktree und der Test-QR-Code mit Raw-GitHub-URL. Die vorhandenen lokalen Unterlagen werden nicht gelöscht oder zurückgesetzt. main.tex, main.pdf, die Bachelorarbeit und der Inhalt der freigegebenen Betriebsanleitung bleiben unverändert.

## Geplante dauerhafte GitHub-Pages-Links

Diese Links sind Veröffentlichungsziele und werden hier **nicht als bereits erreichbar oder Android-geprüft** ausgewiesen:

| Artefakt | Geplantes HTTPS-Ziel |
|---|---|
| Projektseite | https://vidonialex.github.io/pocketlab-voyager2-phyphox/ |
| Deutsch | https://vidonialex.github.io/pocketlab-voyager2-phyphox/experiments/Voyager2_v098_DE.phyphox |
| Deutsch/Englisch, Ziel des dauerhaften Online-QR | https://vidonialex.github.io/pocketlab-voyager2-phyphox/experiments/Voyager2_v098_DE_EN.phyphox |
| Online-QR-PNG | https://vidonialex.github.io/pocketlab-voyager2-phyphox/qr/online_v098.png |
| Offline-Download | https://vidonialex.github.io/pocketlab-voyager2-phyphox/downloads/Voyager2_v098_Offline_QR_DE.zip |
| Offline-PNGs | https://vidonialex.github.io/pocketlab-voyager2-phyphox/qr/offline/v098/QR_01_von_11.png bis QR_11_von_11.png |
| Betriebsanleitung | https://vidonialex.github.io/pocketlab-voyager2-phyphox/manual/v098/Betriebsanleitung_v098.pdf |
| Prüfsummen | https://vidonialex.github.io/pocketlab-voyager2-phyphox/releases/v098/SHA256SUMS.txt |

## Veröffentlichungsgrenze und nächster Ablauf

Kein Push in diesem Auftrag, kein v0.9.8-Tag, kein GitHub Release und keine öffentliche Pages-Umstellung. README und Seite werden nur lokal für die spätere Bereitstellung vorbereitet. main und der temporäre Testbranch bleiben unverändert.

Nach gesonderter Freigabe den identifizierten Stand kontrolliert nach main übernehmen und Pages bereitstellen. Danach die tatsächlichen HTTPS-Bytes gegen die dokumentierten SHA256 prüfen und den dauerhaften Online-QR auf Android mit Messung testen (P01). Erst bei Erfolg den Release im genehmigten Umfang endgültig abschließen. Einzelheiten: [Veröffentlichungsplan](PUBLICATION_PLAN.md).
