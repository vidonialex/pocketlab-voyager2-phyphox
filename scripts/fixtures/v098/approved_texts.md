# Referenztexte für die v0.9.8-Prüfungen

Diese Datei enthält die freigegebenen deutschen und englischen Hilfetexte und CSV-Spaltennamen als Testreferenzen. Der ursprüngliche vollständige Freigabeauftrag ist im unveränderten Release-Tag `v0.9.8` archiviert.

## 2. Tab „Sensorauswahl“

### Ausklappbare Anleitung – Deutsch

**MESSANLEITUNG**

**1 VORBEREITEN**

Schalte den Voyager 2 ein und aktiviere Bluetooth auf dem Smartphone.

Trenne den Voyager 2 gegebenenfalls von der PocketLab-App oder anderen Bluetooth-Apps.

Öffne dieses Experiment in phyphox und verbinde den Voyager 2 über Bluetooth.

Der Gerätename muss den Text „PL Voyager 2“ enthalten. Für mehrere Geräte wird eine eindeutige Nummerierung empfohlen, beispielsweise „PL Voyager 2-01“.

Die Umbenennung erfolgt mit der offiziellen PocketLab-Software, nicht in phyphox.

**2 MESSGRÖSSEN AUSWÄHLEN**

Wähle mit den Schaltern die gewünschten Messgrößen aus. Mehrere Messgrößen können gleichzeitig erfasst werden.

Beschleunigung, Winkelgeschwindigkeit und Magnetfeld haben jeweils drei Komponenten (X, Y, Z). Die übrigen Messgrößen liefern jeweils einen Messkanal.

**3 AUFZEICHNUNG STARTEN**

Tippe oben rechts auf ▶, um die Aufzeichnung in phyphox zu starten.

**4 DATENÜBERTRAGUNG STARTEN**

Tippe anschließend auf „Messdaten STARTEN“, um die Bluetooth-Datenübertragung des Voyager 2 zu aktivieren.

Messwerte und Diagramme erscheinen unter „Bewegung“ und „Umgebung“.

**5 MESSGRÖSSEN WECHSELN**

Der Wechsel zwischen den Ansichten unterbricht die Aufzeichnung nicht.

Zum Ändern der Messgrößen: „Messdaten STOPPEN“ → Auswahl anpassen → „Messdaten STARTEN“. Die phyphox-Aufzeichnung kann dabei weiterlaufen.

Bereits aufgezeichnete Messwerte bleiben erhalten.

**6 MESSUNG BEENDEN**

Tippe zuerst auf „Messdaten STOPPEN“ und pausiere anschließend die Aufzeichnung in phyphox.

**7 DATEN EXPORTIEREN**

⋮ → Daten exportieren → CSV → Speichern oder Teilen.

Das Papierkorb-Symbol löscht die aufgezeichneten Messwerte. Verwende es erst nach erfolgreichem Export.

**PAUSE UND VERBINDUNGSABBRUCH**

Nach einer Pause zuerst ▶ und anschließend „Messdaten STARTEN“. Die umgekehrte Reihenfolge erwies sich bei der Wiederaufnahme als unzuverlässig.

Bei einer Bluetooth-Unterbrechung die Wiederverbindung abwarten. Ist die Aufzeichnung pausiert, gilt derselbe Startablauf.

### Ausklappbare Anleitung – Englisch

**MEASUREMENT GUIDE**

**1 PREPARE**

Turn on Voyager 2 and enable Bluetooth on your phone.

If necessary, disconnect Voyager 2 from the PocketLab app or other Bluetooth apps.

Open this experiment in phyphox and connect Voyager 2 via Bluetooth.

The device name must contain the exact text “PL Voyager 2”. Unique numbering is recommended for multiple devices, for example “PL Voyager 2-01”.

Rename the device using the official PocketLab software, not phyphox.

**2 SELECT QUANTITIES**

Use the switches to select the quantities you want to measure. Multiple quantities can be recorded simultaneously.

Acceleration, angular velocity and magnetic field each have three components (X, Y, Z). Each remaining quantity provides one data channel.

**3 START RECORDING**

Tap ▶ at the top right to start recording in phyphox.

**4 START DATA TRANSFER**

Then tap “START DATA” to enable Bluetooth data transfer from Voyager 2.

Readings and graphs appear under “Motion” and “Environment”.

**5 CHANGE MEASUREMENT QUANTITIES**

Switching between views does not interrupt recording.

To change quantities: “STOP DATA” → Adjust selection → “START DATA”. Recording in phyphox can continue.

Previously recorded values are retained.

**6 STOP MEASUREMENT**

Tap “STOP DATA” first, then pause recording in phyphox.

**7 EXPORT DATA**

⋮ → Export data → CSV → Save or share.

The trash icon deletes recorded values. Use it only after a successful export.

**PAUSE AND DISCONNECTION**

After a pause, tap ▶ first, followed by “START DATA”. The reverse order proved unreliable when resuming.

After a Bluetooth interruption, wait for reconnection. If recording is paused, follow the same start sequence.

## 3. Tab „Bewegung“

### Hilfe – Deutsch

**MESSGRÖSSEN UND EINHEITEN**

**Beschleunigung**

Die Beschleunigung wird entlang der drei Sensorachsen X, Y und Z in m/s² angegeben. Bei ruhendem Sensor beträgt der Betrag des gemessenen Beschleunigungsvektors typischerweise etwa 9,81 m/s².

**Winkelgeschwindigkeit**

Die Winkelgeschwindigkeit beschreibt die Drehbewegung um die jeweilige Sensorachse. Die X-, Y- und Z-Komponenten werden in rad/s angegeben. Das Vorzeichen folgt der Rechte-Hand-Regel.

**Magnetfeld**

Das Magnetometer erfasst die magnetische Flussdichte entlang der drei Sensorachsen in µT. Die gemessenen Komponenten hängen von der Orientierung des Sensors im Magnetfeld ab.

**KOORDINATENSYSTEM UND FARBEN**

Die Pfeile auf der LED-Seite kennzeichnen die Sensorachsen. Bei aufrecht ausgerichteten Pfeilen zeigt +X nach rechts, +Y nach oben und +Z senkrecht aus der LED-Seite heraus.

In den Diagrammen gilt: X = Rot, Y = Blau, Z = Grün.

Negative Werte kennzeichnen Komponenten entgegen der positiven Achsenrichtung beziehungsweise die entgegengesetzte Drehrichtung.

**EINHEITEN UND UMRECHNUNG**

Die übertragenen Beschleunigungswerte werden von g₀ in m/s² und die Winkelgeschwindigkeiten von °/s in rad/s umgerechnet. Anzeige und CSV-Export verwenden die umgerechneten Werte.

1 g₀ = 9,80665 m/s²

1 °/s = π/180 rad/s ≈ 0,0174533 rad/s; 1 µT = 10⁻⁶ T.

**ZEITACHSE**

Die Zeitachse wird aus den Bluetooth-Empfangszeiten und einem für die Rekonstruktion verwendeten Abtastintervall von 0,05 s berechnet.

Die Zeitwerte sind keine geräteinternen Zeitstempel. Messpausen bleiben als zeitliche Lücken erkennbar.

### Hilfe – Englisch

**QUANTITIES AND UNITS**

**Acceleration**

Acceleration is measured along the three sensor axes X, Y and Z in m/s². When the sensor is stationary, the magnitude of the measured acceleration vector is typically about 9.81 m/s².

**Angular Velocity**

Angular velocity describes rotation about each sensor axis. The X, Y and Z components are given in rad/s. The sign follows the right-hand rule.

**Magnetic Field**

The magnetometer measures magnetic flux density along the three sensor axes in µT. The measured components depend on the sensor's orientation in the magnetic field.

**COORDINATE SYSTEM AND COLORS**

The arrows on the LED face indicate the sensor axes. With the arrows upright, +X points right, +Y points up and +Z points outward, perpendicular to the LED face.

In the graphs: X = red, Y = blue, Z = green.

Negative values indicate components opposite to the positive axis direction or rotation in the opposite direction.

**UNITS AND CONVERSIONS**

Transmitted acceleration values are converted from g₀ to m/s² and angular velocity from °/s to rad/s. The converted values are used in the display and CSV export.

1 g₀ = 9.80665 m/s²

1 °/s = π/180 rad/s ≈ 0.0174533 rad/s; 1 µT = 10⁻⁶ T.

**TIME AXIS**

The time axis is calculated from Bluetooth reception times using a sampling interval of 0.05 s for reconstruction.

The time values are not hardware timestamps. Recording pauses remain visible as gaps.

## 4. Tab „Umgebung“

### Hilfe – Deutsch

**MESSGRÖSSEN UND EINHEITEN**

**Temperatursonde**

Die externe Temperatursonde muss am Voyager 2 angeschlossen sein. Sie misst die Temperatur in °C. Eine unabhängige Kalibrierung mit einem Referenzthermometer wurde nicht durchgeführt.

**Interne Temperatur**

Der Sensor misst die Temperatur im Geräteinneren in °C. Diese kann von der Umgebungstemperatur abweichen.

**Luftdruck**

Die Anzeige erfolgt in hPa, der CSV-Export in Pa. Es gilt: 1 hPa = 100 Pa.

**Relative Luftfeuchtigkeit**

Die relative Luftfeuchtigkeit wird in Prozent angegeben. Der Wert beschreibt nicht den Volumenanteil von Wasserdampf in der Luft.

**Hitzeindex**

Der Hitzeindex ist eine aus Temperatur und Luftfeuchtigkeit abgeleitete Größe. Er wird vom Voyager 2 übertragen und in phyphox nicht selbst berechnet.

**Beleuchtungsstärke**

Der Sensor erfasst die auf ihn treffende Beleuchtungsstärke in Lux (lx).

**IR-ENTFERNUNG**

Der IR-Entfernungssensor besitzt einen angegebenen Messbereich von 0,001 bis 6,0 m. Werte außerhalb dieses Bereichs sind nicht als gültige Entfernungsmessungen zu interpretieren.

Die Diagrammachse ist auf 0–6 m begrenzt. Außerhalb liegende Werte bleiben in der numerischen Anzeige und im CSV-Export erhalten. Sie werden nicht automatisch korrigiert oder entfernt.

**MESSWERTE LESEN**

Zu jeder ausgewählten Messgröße erscheinen der zuletzt empfangene Messwert und ein Diagramm des zeitlichen Verlaufs.

Nicht ausgewählte Messgrößen bleiben ausgeblendet.

**DATENQUALITÄT**

Nach dem Start der Datenübertragung wird bei Temperatursonde, interner Temperatur, Luftdruck, relativer Luftfeuchtigkeit, Hitzeindex und Beleuchtungsstärke das erste passende Datenpaket nicht gespeichert. Bewegungsmessungen und IR-Entfernung sind davon ausgenommen.

Dieser Initialisierungsfilter kann anfängliche Einschwingwerte ausblenden, ersetzt jedoch keine Kalibrierung.

### Hilfe – Englisch

**QUANTITIES AND UNITS**

**Temperature Probe**

The external temperature probe must be connected to Voyager 2. It measures temperature in °C. Independent calibration against a reference thermometer has not been performed.

**Internal Temperature**

The sensor measures the temperature inside the device in °C. This may differ from the ambient temperature.

**Barometric Pressure**

Values are displayed in hPa and exported to CSV in Pa. The conversion is 1 hPa = 100 Pa.

**Relative Humidity**

Relative humidity is expressed as a percentage. It does not represent the volume fraction of water vapour in air.

**Heat Index**

The heat index is a quantity derived from temperature and humidity. It is transmitted by Voyager 2 and is not calculated within phyphox.

**Illuminance**

The sensor measures the incident illuminance in lux (lx).

**IR RANGEFINDER**

The IR rangefinder has a specified measurement range of 0.001 to 6.0 m. Values outside this range must not be interpreted as valid distance measurements.

The graph axis is limited to 0–6 m. Values outside this range remain available in the numerical display and CSV export. They are not automatically corrected or removed.

**READING MEASUREMENTS**

Each selected quantity displays the latest received value and a graph of its variation over time.

Unselected quantities remain hidden.

**DATA QUALITY**

After data transfer starts, the first matching data packet is not stored for the temperature probe, internal temperature, barometric pressure, relative humidity, heat index and illuminance. Motion measurements and IR distance are excluded from this filter.

This initialisation filter may suppress initial settling values but does not replace calibration.

## 5. Tab „Status“

### Hilfe – Deutsch

**DIAGNOSEWERTE**

„Letzter Befehl“ zeigt den zuletzt ausgelösten START- oder STOPP-Befehl. −1 bedeutet, dass noch kein Befehl ausgeführt wurde. Die Anzeige bestätigt keine Reaktion des Sensors.

„Ausgewählte Datenkanäle“ zählt die numerischen Kanäle. Die drei Bewegungsmessgrößen besitzen jeweils drei Komponenten, die übrigen Messgrößen jeweils eine.

Die erwartete Anzahl an Float32-Werten ergibt sich aus der Sensorauswahl. Der angezeigte Wert des letzten Prüfschritts kann auch bei bereits gespeicherten Messdaten null betragen.

Der Startfilter zeigt an, ob das erste passende Paket für die gefilterten Umgebungsgrößen erkannt wurde. Die Messwertzähler geben die aktuell gespeicherten Werte an.

**PROBLEME BEHEBEN**

**KEINE MESSWERTE?**

1. Prüfe die Bluetooth-Verbindung zum Voyager 2.
2. Wähle mindestens eine Messgröße aus.
3. Starte ▶ und anschließend „Messdaten STARTEN“.

**VERBINDUNG UNTERBROCHEN?**

1. Prüfe, ob Bluetooth am Smartphone aktiviert ist.
2. Warte auf die Wiederverbindung in phyphox.
3. Falls die Aufzeichnung pausiert wurde: ▶ → „Messdaten STARTEN“.

**KEINE VERBINDUNG ZUM SENSOR?**

1. Prüfe, ob der Voyager 2 eingeschaltet ist.
2. Trenne bestehende Verbindungen mit PocketLab oder anderen Apps.
3. Öffne das phyphox-Experiment gegebenenfalls erneut.

**UNPLAUSIBLE MESSWERTE?**

Überprüfe die ausgewählte Messgröße.

Nach einem Sensorwechsel können kurzzeitig Einschwingwerte auftreten.

**NaN IM CSV-EXPORT?**

NaN steht für „Not a Number“. Unterschiedlich lange Messreihen werden beim CSV-Export mit NaN aufgefüllt. NaN kann auch einen fehlenden oder ungültigen Zahlenwert kennzeichnen und darf nicht als null interpretiert werden.

Jede Messgröße besitzt eine eigene Zeitspalte. Die zeitliche Zuordnung erfolgt anhand der Zeitwerte, nicht anhand der Zeilennummern.

**PUFFER UND PAKETPRÜFUNG**

Pro Analysezyklus werden bis zu acht BLE-Benachrichtigungen verarbeitet. Weitere Benachrichtigungen bleiben zwischengespeichert.

Datenblöcke mit ungültigen Headern oder inkonsistenter Gesamtzahl an Messwerten werden vollständig verworfen. Der Verwerfungszähler erfasst diese softwareseitigen Verwerfungen, nicht die tatsächlichen Funkverluste.

Zum Beenden zuerst „Messdaten STOPPEN“ drücken. Falls noch Bluetooth-Benachrichtigungen zwischengespeichert sind, deren Verarbeitung abwarten. Erst danach die phyphox-Aufzeichnung pausieren oder das Experiment verlassen.

### Hilfe – Englisch

**DIAGNOSTIC VALUES**

“Last command” shows the most recent START or STOP command. −1 means no command has been issued. This does not confirm a response from the sensor.

“Selected data channels” counts numeric channels. Each motion quantity has three components; each remaining quantity has one.

The expected Float32 count depends on the selected quantities. The value for the last processing step may be zero even when measurement data has already been stored.

The startup filter indicates whether the first matching packet for the filtered environmental quantities has been detected. Sample counters show the values currently stored.

**TROUBLESHOOTING**

**NO MEASUREMENT DATA?**

1. Check the Bluetooth connection to Voyager 2.
2. Select at least one measurement quantity.
3. Start ▶, then tap “START DATA”.

**CONNECTION LOST?**

1. Check that Bluetooth is enabled on your phone.
2. Wait for phyphox to reconnect.
3. If recording was paused: ▶ → “START DATA”.

**CANNOT CONNECT TO THE SENSOR?**

1. Check that Voyager 2 is switched on.
2. Disconnect existing connections from PocketLab or other apps.
3. Reopen the phyphox experiment if necessary.

**UNEXPECTED READINGS?**

Check the selected measurement quantity.

Brief settling transients may occur after changing sensors.

**NaN IN THE CSV EXPORT?**

NaN stands for “Not a Number”. Measurement series of different lengths are padded with NaN during CSV export. NaN may also indicate a missing or invalid numeric value and must not be treated as zero.

Each quantity has its own time column. Measurements must be aligned using their time values, not row numbers.

**BUFFER AND PACKET VALIDATION**

Up to eight BLE notifications are processed per analysis cycle. Additional notifications remain buffered.

Data batches with invalid headers or inconsistent total sample counts are discarded entirely. The discard counter records these software-level rejections, not actual wireless packet losses.

To finish, tap “STOP DATA” first. If Bluetooth notifications are still buffered, allow them to be processed. Only then pause recording in phyphox or leave the experiment.

## 6. Ende der Hilfetext-Referenzen

## 7. CSV-Export

### Alle 26 Spalten in unveränderter Reihenfolge

| Datencontainer | Deutsch | Englisch |
|---|---|---|
| t_acc | Beschleunigung – Zeit (s, geschätzt) | Acceleration – Time (s, estimated) |
| ax | Beschleunigung X (m/s²) | Acceleration X (m/s²) |
| ay | Beschleunigung Y (m/s²) | Acceleration Y (m/s²) |
| az | Beschleunigung Z (m/s²) | Acceleration Z (m/s²) |
| t_gyro | Winkelgeschwindigkeit – Zeit (s, geschätzt) | Angular Velocity – Time (s, estimated) |
| wx | Winkelgeschwindigkeit X (rad/s) | Angular Velocity X (rad/s) |
| wy | Winkelgeschwindigkeit Y (rad/s) | Angular Velocity Y (rad/s) |
| wz | Winkelgeschwindigkeit Z (rad/s) | Angular Velocity Z (rad/s) |
| t_mag | Magnetfeld – Zeit (s, geschätzt) | Magnetic Field – Time (s, estimated) |
| bx | Magnetfeld X (µT) | Magnetic Field X (µT) |
| by | Magnetfeld Y (µT) | Magnetic Field Y (µT) |
| bz | Magnetfeld Z (µT) | Magnetic Field Z (µT) |
| t_temp | Interne Temperatur – Zeit (s, geschätzt) | Internal Temperature – Time (s, estimated) |
| temp | Interne Temperatur (°C) | Internal Temperature (°C) |
| t_press | Luftdruck – Zeit (s, geschätzt) | Barometric Pressure – Time (s, estimated) |
| press | Luftdruck (Pa) | Barometric Pressure (Pa) |
| t_hum | Relative Luftfeuchtigkeit – Zeit (s, geschätzt) | Relative Humidity – Time (s, estimated) |
| humidity | Relative Luftfeuchtigkeit (%) | Relative Humidity (%) |
| t_heat | Hitzeindex – Zeit (s, geschätzt) | Heat Index – Time (s, estimated) |
| heat | Hitzeindex (°C) | Heat Index (°C) |
| t_light | Beleuchtungsstärke – Zeit (s, geschätzt) | Illuminance – Time (s, estimated) |
| light | Beleuchtungsstärke (lx) | Illuminance (lx) |
| t_probe | Temperatursonde – Zeit (s, geschätzt) | Temperature Probe – Time (s, estimated) |
| probe | Temperatursonde (°C) | Temperature Probe (°C) |
| t_ir | IR-Entfernung – Zeit (s, geschätzt) | IR Rangefinder – Time (s, estimated) |
| ir | IR-Entfernung (m) | IR Rangefinder (m) |

## 8. Ende der Referenzdaten
