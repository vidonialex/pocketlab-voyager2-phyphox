# Geplanter Veröffentlichungsablauf v0.9.8

## Jetzt abgeschlossen

Releasebestand lokal vervollständigen, alle statischen Prüfungen ausführen, Prüfsummen dokumentieren und ausschließlich geprüfte Änderungen auf dev/copyright-info-098 committen. Kein Push, Tag oder GitHub Release in diesem Auftrag. main bleibt unverändert. Lokale Vorbereitungsberichte und temporärer Test-Worktree werden nicht übernommen.

## Nach gesonderter Freigabe des Autors

1. Freigegebenen Commit und alle Artefaktprüfsummen nochmals prüfen. Den Entwicklungsbranch kontrolliert bereitstellen und den freigegebenen Stand nach main übernehmen. Frühere Releases/Tags und ihre Dateien nicht verändern.
2. Die für die Vorbereitungsphase sichtbaren Statushinweise in README/Projektseite entsprechend der tatsächlichen Bereitstellung aktualisieren. GitHub Pages vom freigegebenen main-Stand bereitstellen.
3. Die geplanten HTTPS-Datei-, PDF-, ZIP- und QR-Links abrufen. Status, ausgelieferte Bytes und SHA256 gegen release_manifest_v098.json vergleichen. Den dauerhaften Online-QR-Code auf exakt die geplante Pages-Datei-URL decodieren.
4. **P01: Der Autor scannt den dauerhaften v0.9.8-Online-QR-Code auf Android, importiert das Experiment und führt eine Messung durch.** Ergebnis, tatsächlich geladene Datei-Prüfsumme und Zieladresse dokumentieren. Bei Fehlschlag nicht als endgültig veröffentlicht deklarieren; Ursache klären.
5. Erst nach erfolgreicher P01-Kontrolle den Release endgültig abschließen: Veröffentlichungsstatus und Abnahmenachweis aktualisieren, genehmigten v0.9.8-Tag setzen und GitHub Release mit den geprüften Assets erstellen. Das gesonderte Freigabesignal muss diese Veröffentlichungsschritte abdecken; sonst Freigabe einholen.
6. Temporären Testbranch/Worktree nur bei gesondertem Auftrag entfernen. Dieser Auftrag löscht oder ändert ihn nicht.

Die ursprüngliche 16/16-Android-Abnahme bleibt als abgeschlossene Funktionsabnahme erhalten. Die dauerhafte Pages-Prüfung P01 wird als zusätzlicher Veröffentlichungsschritt geführt.
