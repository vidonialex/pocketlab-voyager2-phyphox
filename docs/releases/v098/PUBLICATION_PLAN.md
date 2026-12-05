# Veröffentlichungsablauf v0.9.8 (historischer Plan)

**Archivierter Planungsstand:** Die Veröffentlichung erfolgte am 04.12.2026. Der Tag `v0.9.8` und die sechs Release-Assets sind veröffentlicht; die folgenden Schritte dokumentieren die zuvor festgelegte Reihenfolge und sind keine offenen Aufgaben.

Die vollständige Veröffentlichung ist durch den Autor ausdrücklich freigegeben. Die Android-Abnahme ist mit 16/16 Tests abgeschlossen; auch die zusätzliche Kontrolle P01 des endgültigen Pages-QR-Codes mit Bluetooth-Messung ist durch den Autor bestätigt bestanden.

Die Veröffentlichung erfolgt in dieser Reihenfolge:

1. Aktuellen origin/main-Stand abrufen und den freigegebenen Release-Commit abae7c0 kontrolliert in einem separaten Integrationsbranch mergen. Bereits veröffentlichte DE/EN-Datei und Online-PNG bytegleich erhalten.
2. Versionsmetadaten, README, Projektseite und Abnahmebericht aktualisieren. Alle geprüften Downloads unverändert übernehmen; altes Manifest und frühere Versionsartefakte erhalten.
3. Sämtliche statischen Prüfungen einschließlich aller Sensorkombinationen, Hilfen, CSV, BLE, QR-Decodierung, ZIP-Inhalt und lokaler Links ausführen. Bei unerwarteten Konflikten, abweichenden Artefaktprüfsummen oder Testfehlern vor der Veröffentlichung stoppen und Ursache dokumentieren.
4. Den geprüften Integrationsstand nach main übernehmen und regulär pushen. Pages-Build prüfen; alle öffentlichen v0.9.8-Downloads sowie historische Artefakte erneut abrufen und gegen SHA256 vergleichen.
5. Erst nach erfolgreicher Pages- und Downloadprüfung den annotierten Tag v0.9.8 auf dem finalen Commit erstellen, ohne einen vorhandenen Tag zu überschreiben. Tag pushen und öffentlichen GitHub-Release mit den sechs freigegebenen Assets erstellen.
6. Release-Sichtbarkeit, Tag-Ziel, alle sechs herunterladbaren Assets, Pages und historische Versionen abschließend prüfen. Vollständige Commit-/Tag-IDs und tatsächliche HTTPS-Ergebnisse im Abschlussbericht dokumentieren.

Der temporäre Testbranch test-v098-online-qr bleibt für die Nachvollziehbarkeit erhalten. Kein Force-Push, Hard-Reset oder Überschreiben historischer Tags/Releases. Die Bachelorarbeit und der Inhalt der freigegebenen Anleitung bleiben unangetastet.
