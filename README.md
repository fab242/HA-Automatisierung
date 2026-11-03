# HA-Automatisierung

## Geplante Tür-Zusammenlegung v2.0 – PR #9 (03.11.2026)

**Nur GitHub-Entwurf.** Die zwei bisherigen HA-Automationen bleiben
unverändert aktiv. Kein Merge und kein HA-Deployment erfolgt durch diesen PR.

### Architektur und Identität

- `automations/Tür_Schloss - Steuerung - v2.0.yaml`: Hauptautomation,
  ID `tur_halb_verschlossen_bereinigen`, vorgesehene HA-Entity-ID
  `automation.tur_halb_verschlossen_bereinigen`. Zwei bisherige Trigger:
  30 Sekunden `binary_sensor.wohnungstur_halb_verschlossen` von off nach
  on sowie `person.fabian_herz` verlässt `zone.home`.
- `scripts/Tür_Schloss - Korrektur - v2.0.yaml`: **neues eigenständiges
  Skript**, gewünschte Entity-ID `script.tur_schloss_korrektur`.
  Es gehört nicht in `automations/`; Skript-Import und Entity-ID müssen
  separat in HA geprüft und freigegeben werden.
- Hauptautomation `mode: parallel`: Rückkehrmodus wird direkt über
  `input_boolean.turn_on` auf `input_boolean.tur_ruckkehrmodus`
  gesetzt. Der Schlosszweig startet `script.turn_on` **ohne auf das
  Skriptende zu warten**. Ein direkter Aufruf `script.tur_schloss_korrektur`
  wäre synchron und ist hier unzulässig.
- Exklusives Skript `mode: single`: Nur ein Schlosskorrekturlauf
  gleichzeitig; weitere Starts während des Motoraufrufs oder der
  anschließenden 5-Minuten-Wartezeit werden verworfen.
- Persistente 300-Sekunden-Sperre durch
  `input_datetime.tur_schloss_letzte_korrektur` (Datum und Uhrzeit).
  Fehlender, ungültiger oder zukünftiger Wert verhindert den Motorbefehl.
  Zeitstempel wird nur innerhalb eines ausgewählten Motorzweigs direkt\n  vor dem Motorversuch geschrieben. Ohne ausgewählten Motorzweig gibt es\n  weder Zeitstempel noch Delay. Nach erfolgreichem
  Serviceaufruf hält das Skript den exklusiven Lauf weitere fünf Minuten.
  Bei Motor-Servicefehler kann der Lauf vor dieser Wartezeit abbrechen;
  der Zeitstempel sperrt trotzdem 300 Sekunden ab Versuchsbeginn.
- Der Sensor wird vor dem Zeitstempel und innerhalb des gewählten\n  Motorzweigs geprüft;
  `unknown`/`unavailable` der Person verhindert jede Schlossaktion.
  Bei `home` wird entriegelt, bei anderem validen Zustand verriegelt.
- `mode: parallel` der Hauptautomation hat `max: 25`. Bei mehr als
  25 gleichzeitigen Starts sind verworfene Trigger möglich; absolute
  Zustellgarantie bei Überlast oder HA-Ausfall besteht nicht.

### Fehlerfälle und Sicherheitsgrenzen

| Fall | Geplantes Verhalten |
| --- | --- |
| Schloss-Serviceaufruf hängt | Exklusives Skript bleibt belegt; Rückkehrmodus wird nicht durch den Schlosslauf blockiert |
| Zweites Schlossereignis während laufendem Skript | Durch `mode: single` verworfen; kein zweiter Motorbefehl aus diesem Skript |
| Motor-Servicefehler | Skript kann abbrechen; Zeitstempel sperrt mindestens 300 Sekunden ab dem Versuchsbeginn |
| Helfer fehlt, ist ungültig oder liegt in der Zukunft | Kein Schlossbefehl (fail closed) |
| Zeitstempel-Schreibfehler | Standard-HA-Abbruch; kein Schlossbefehl, solange `continue_on_error` nicht aktiviert wird |
| Sensor nicht mehr halb verschlossen | Kein Schlossbefehl, kein neuer Zeitstempel, kein Delay |
| Anwesenheit unbekannt/nicht verfügbar | Kein Schlossbefehl, kein neuer Zeitstempel, kein Delay |
| HA-Neustart während Skript oder Motorbefehl | Laufzeit-Exklusivität geht verloren; persistenter Zeitstempel bleibt, aber physischer Motorzustand muss vor Wiederanlauf verifiziert werden |
| Uhrzeit springt vorwärts | Zeitbasierte Sperre kann verkürzt werden; Zeitquelle und Neustartverhalten prüfen |
| Andere Skripte, HomeKit, Node-RED oder manuelle Bedienung | Nicht von dieser Skriptsperre erfasst; keine globale Motorsperre |

**Wichtig:** Die Sperre schützt nur die automatischen Schlosskorrekturen
dieses Skripts. Sie garantiert keine geräteweite Verriegelung und kann
bei HA-Neustart, Zeitkorrektur oder externen Motorbefehlen keine
Ende-zu-Ende-Sicherheit beweisen. Keine automatische Wiederholung bei
unbekanntem Motorergebnis implementieren.

### Voraussetzungen für eine später gesondert freizugebende HA-Migration

1. Beide alten Automationen und Aktivierungszustände sichern und
   Sicherungen prüfen; Referenzen auf
   `automation.tur_ruckkehrmodus_beim_verlassen` in HA,
   Node-RED, HomeKit und externen Verbrauchern klären.
2. Den persistenten Datum-und-Uhrzeit-Helfer
   `input_datetime.tur_schloss_letzte_korrektur` anlegen und auf einen
   gültigen Zeitpunkt mindestens 300 Sekunden in der Vergangenheit
   initialisieren; Zeitquelle/Neustartverhalten prüfen.
3. Das neue **Skript** separat in HA anlegen und die tatsächliche
   Entity-ID `script.tur_schloss_korrektur` bestätigen; kein ungeprüftes
   `!include_dir_list`-Schema für Skripte verwenden.
4. Neue Automation auf Syntax, Referenzen, Trigger-IDs, UI-Verwaltung
   und ID-Kollisionen prüfen; die alte Schloss-ID beibehalten.
   Erst kontrolliert alte Automationen deaktivieren und neue aktivieren.
5. Nur mit separater HA-Testfreigabe: Rückkehrmodus bei hängendem
   (simuliertem) Skript, wiederholte Sensorereignisse, 299/300/301
   Sekunden, Helferfehler, Motorfehler, unbekannte Anwesenheit,
   Neustart, Uhrzeitsprung und Queue-/Parallel-Überlast prüfen.
   Reale Motorbefehle nur nach ausdrücklicher Freigabe.
6. Rollback: neue Automation und neues Skript deaktivieren;
   gesicherte Alt-Automationen und Zustände wiederherstellen;
   Helfer nicht ungeprüft löschen. HA-Import, Aktivierung,
   Deaktivierung, Reload und Neustart jeweils separat freigeben.

### Statische Regressionstests\n\n\`tests/test_tuer_schloss_v2.py\` prüft YAML-Struktur und\nSicherheitsinvarianten ohne HA-Zugriff (Python + PyYAML):\n\`python -m unittest discover -s tests -p 'test_tuer_schloss_v2.py'\`.\nPrüffälle: bestehende ID/Trigger, nicht blockierender Rückkehrmodus,\n\`mode: single\`, 300-Sekunden-Guard, beide Motorzweige mit\nZeitstempel vor Befehl und Delay danach, kein Default-Zweig,\nSensor-Recheck und unbekannte Anwesenheit.\nDiese Tests sind **statisch**: Sie simulieren weder Motorlauf noch\nHA-Fehler/Neustart oder die tatsächliche Laufzeitsemantik.\nBei Änderungen am YAML müssen die Tests erneut ausgeführt werden.\n\n### Prüfstand

Die **Aufruf-Semantik** ist in der offiziellen HA-Dokumentation bestätigt:
`script.turn_on` startet im Hintergrund, ein direkter `script.NAME`-
Aufruf wartet. `mode: single` verwirft parallele Starts.
Dies ist ein GitHub-Entwurf, **kein** tatsächlicher HA-Laufzeit-,
Konfigurations- oder Motor-Test. Vor Merge und vor HA-Aktivierung
verbleiben die oben genannten Risiken und Prüfungen.

Einmaliger, lesender Export der **26 Home-Assistant-Automatisierungen** vom **26.10.2026** in GitHub (21 aktiv, 5 deaktiviert). Jede Automation liegt als eigenes YAML-Mapping in `automations/`.

- **Quelle/führendes System:** die laufende Home-Assistant-Instanz und deren UI.
- **GitHub:** separate Ablage und Versionsverwaltung. **Keine automatische Synchronisierung.**
- Änderungen in diesem Repository bewirken **keine** Änderung an Home Assistant. Ein späterer Import, ein Automations-Reload, eine Umstellung von `configuration.yaml` oder ein HA-Neustart benötigen jeweils separate Prüfung und ausdrückliche Freigabe.
- IDs, Aliasse, Trigger, Bedingungen, Aktionen, Blueprint-Inputs und Modi stammen unverändert aus Home Assistant; **Ausnahme:** ein sensitiver `webhook_id` wurde durch eine Secret-Referenz ersetzt (siehe unten).
- Ein YAML-Export bildet den aktiv/deaktiviert-Status nicht in jedem Fall ab; der beobachtete Live-Status ist in [STATUS.md](STATUS.md) dokumentiert.
- **Nicht im Umfang:** Skripte, Szenen, Helfer, `configuration.yaml`, Blueprints als Dateien, HA-interne Registry-Einträge und Secrets.

## Dateinamen und HA-Aliasse

Grundsätzlich entspricht `automations/<HA-Alias>.yaml` exakt dem Alias. Beim historischen Export vom 26.10.2026 mussten fünf ausdrücklich genehmigte Dateinamen-Ausnahmen wegen unzulässiger Pfadzeichen verwendet werden; ihre ursprünglichen `alias`-Felder wurden beim Export unverändert übernommen:

| Originalalias in Home Assistant | Dateiname in `automations/` |
| --- | --- |
| `Kinderzimmer Schreibtisch Strom Ein/Aus schalten` | `Kinderzimmer Schreibtisch Strom Ein-Aus schalten.yaml` |
| `Psychotherapie-Termine: Meldung vom Unraid-Browser` | `Psychotherapie-Termine - Meldung vom Unraid-Browser.yaml` |
| `Psychotherapie-Termine: Überwachung ausgefallen` | `Psychotherapie-Termine - Überwachung ausgefallen.yaml` |
| `Tür: Halb verschlossen bereinigen` | `Tür - Halb verschlossen bereinigen.yaml` |
| `Tür: Rückkehrmodus beim Verlassen` | `Tür - Rückkehrmodus beim Verlassen.yaml` |

### Einmalige Namensmigration – GitHub-Vorbereitung (01.11.2026)

Die obige Tabelle bleibt als **historische Exportdokumentation** erhalten. Auf dem Branch `docs/alias-ausnahmen-migration-v1.0-20261101` werden ausschließlich diese fünf Bestandsautomatisierungen durch neuen YAML-`alias` und identischen Dateistamm gemäß `Bereich_Objekt[_Variante] - Typ - v1.0` für einen Pull Request vorbereitet:

| Historischer HA-Alias | Vorbereiteter neuer Alias | Neuer YAML-Pfad |
| --- | --- | --- |
| `Kinderzimmer Schreibtisch Strom Ein/Aus schalten` | `Kinderzimmer_Schreibtisch - Steuerung - v1.0` | `automations/Kinderzimmer_Schreibtisch - Steuerung - v1.0.yaml` |
| `Psychotherapie-Termine: Meldung vom Unraid-Browser` | `Termine_Psychotherapie - Benachrichtigung - v1.0` | `automations/Termine_Psychotherapie - Benachrichtigung - v1.0.yaml` |
| `Psychotherapie-Termine: Überwachung ausgefallen` | `Termine_Psychotherapie - Überwachung - v1.0` | `automations/Termine_Psychotherapie - Überwachung - v1.0.yaml` |
| `Tür: Halb verschlossen bereinigen` | `Tür_Schloss - Korrektur - v1.0` | `automations/Tür_Schloss - Korrektur - v1.0.yaml` |
| `Tür: Rückkehrmodus beim Verlassen` | `Tür_Rückkehrmodus - Steuerung - v1.0` | `automations/Tür_Rückkehrmodus - Steuerung - v1.0.yaml` |

Die bestehenden `id`-Werte, Trigger, Bedingungen, Aktionen, Modi, Blueprint-Inputs, Referenzen und Secrets bleiben erhalten. Die Entity-IDs der laufenden HA-Automatisierungen sind **nicht** Bestandteil dieser GitHub-Umbenennung; Änderungen daran dürfen nicht stillschweigend erfolgen. Nach der PR-Erstellung sind die Dateien ausschließlich im Arbeitsbranch geändert, **nicht automatisch in `main` oder in Home Assistant**. Merge und jede tatsächliche HA-Live-Umbenennung erfordern jeweils eine eigene ausdrückliche Freigabe. Für die beiden Termin-Automatisierungen ist der deaktivierte HA-Zustand zu bewahren; für die Tür-Automatisierungen sind vor einer HA-Live-Umstellung die Sicherheitsfolgen erneut zu prüfen.

## Weitere 20 Namensmigrationen – GitHub-Vorbereitung (03.11.2026)

Nach der zentralen Regeländerung (PR #12, Merge 03.11.2026) und ausdrücklicher Fach-GitHub-Freigabe werden ausschließlich die 20 übrigen Bestandsautomationen auf Branch `docs/automation-alias-migration-20-v1.0-20261103` umbenannt. Jeder YAML-Dateistamm entspricht dem neuen Alias; in der YAML ändert sich nur das Feld `alias`. Fünf zuvor bereits migrierte Ausnahmen bleiben unberührt; die historischen Tabellen oben bleiben erhalten.

| Bisheriger Alias (HA-Live) | Geplanter GitHub-Alias | Neuer YAML-Pfad |
| --- | --- | --- |
| `Advanced Heating Control Bad` | `Bad_Heizung - Regelung - v1.0` | `automations/Bad_Heizung - Regelung - v1.0.yaml` |
| `Advanced Heating Control Kinderzimmer` | `Kinderzimmer_Heizung - Regelung - v1.0` | `automations/Kinderzimmer_Heizung - Regelung - v1.0.yaml` |
| `Advanced Heating Control Küche` | `Küche_Heizung - Regelung - v1.0` | `automations/Küche_Heizung - Regelung - v1.0.yaml` |
| `Advanced Heating Control Schlafzimmer` | `Schlafzimmer_Heizung - Regelung - v1.0` | `automations/Schlafzimmer_Heizung - Regelung - v1.0.yaml` |
| `Advanced Heating Control Wohnzimmer` | `Wohnzimmer_Heizung - Regelung - v1.0` | `automations/Wohnzimmer_Heizung - Regelung - v1.0.yaml` |
| `Bad Licht` | `Bad_Licht - Steuerung - v1.0` | `automations/Bad_Licht - Steuerung - v1.0.yaml` |
| `Batterie unter 15%` | `Batterien_Unter15Prozent - Benachrichtigung - v1.0` | `automations/Batterien_Unter15Prozent - Benachrichtigung - v1.0.yaml` |
| `Heizung – Fenstersperre` | `Heizung_Fenster - Sperre - v1.0` | `automations/Heizung_Fenster - Sperre - v1.0.yaml` |
| `Heizzeit – Kalender abgleichen` | `Heizzeit_Kalender - Abgleich - v1.0` | `automations/Heizzeit_Kalender - Abgleich - v1.0.yaml` |
| `Küche LED Unterschrank Spüle` | `Küche_Unterschranklicht - Steuerung - v1.0` | `automations/Küche_Unterschranklicht - Steuerung - v1.0.yaml` |
| `Morgenroutine Nachrichten vorbereiten` | `Morgenroutine_Nachrichten - Vorbereitung - v1.0` | `automations/Morgenroutine_Nachrichten - Vorbereitung - v1.0.yaml` |
| `Morgenroutine bei Abwesenheit stoppen` | `Morgenroutine_Abwesenheit - Stopp - v1.0` | `automations/Morgenroutine_Abwesenheit - Stopp - v1.0.yaml` |
| `Schlafzimmer Bettlicht` | `Schlafzimmer_Bettlicht - Steuerung - v1.0` | `automations/Schlafzimmer_Bettlicht - Steuerung - v1.0.yaml` |
| `Vertretungsplan 7b – Sensor nach Abruf aktualisieren` | `Vertretungsplan_7b - Sensoraktualisierung - v1.0` | `automations/Vertretungsplan_7b - Sensoraktualisierung - v1.0.yaml` |
| `Wand Licht Sonnenuntergang` | `Wohnzimmer_Wandlicht_Sonnenuntergang - Steuerung - v1.0` | `automations/Wohnzimmer_Wandlicht_Sonnenuntergang - Steuerung - v1.0.yaml` |
| `Wohnzimmer Diffusor – 19–21 Uhr bei Anwesenheit` | `Wohnzimmer_Diffusor_Zeitfenster - Steuerung - v1.0` | `automations/Wohnzimmer_Diffusor_Zeitfenster - Steuerung - v1.0.yaml` |
| `Wohnzimmer Diffusor – Licht immer aus` | `Wohnzimmer_Diffusor_Licht - Abschaltung - v1.0` | `automations/Wohnzimmer_Diffusor_Licht - Abschaltung - v1.0.yaml` |
| `Wohnzimmer Diffusor – Manueller Start maximal 60 Minuten` | `Wohnzimmer_Diffusor_Manuell - Zeitbegrenzung - v1.0` | `automations/Wohnzimmer_Diffusor_Manuell - Zeitbegrenzung - v1.0.yaml` |
| `Wohnzimmer Lichtschalter Bilder` | `Wohnzimmer_Bilderschalter - Steuerung - v1.0` | `automations/Wohnzimmer_Bilderschalter - Steuerung - v1.0.yaml` |
| `Wohnzimmer Wand Licht` | `Wohnzimmer_Wandlicht_Schalter - Steuerung - v1.0` | `automations/Wohnzimmer_Wandlicht_Schalter - Steuerung - v1.0.yaml` |

Der Bestand bleibt **25 YAML-Dateien**. HA-Konfigurations-IDs, HA-Entity-IDs, Trigger, Bedingungen, Aktionen, Modi, Blueprints/Inputs, Referenzen und Secrets bleiben unverändert. Dies ist **nur GitHub-PR-Vorbereitung**; kein Merge, keine HA-Live-Umbenennung, kein Reload und keine Aktivierungsänderung. Hierfür sind gesonderte ausdrückliche Freigaben erforderlich. PR #9 zur Tür-/Schlosslogik bleibt unabhängig; dortige Tür-YAML-Dateien sind nicht betroffen. Für die stabile Zuordnung und die vor der Migration beobachteten Zustände siehe [STATUS.md](STATUS.md).

## Blueprint-Abhängigkeiten

Sechs Automatisierungen verwenden bestehende Blueprints und speichern nur deren Referenz und Inputs. **Die Blueprint-Quelldateien sind nicht Teil dieses Exports:**

- `panhans/advanced_heating_control.yaml` – **5** Instanzen (Bad, Kinderzimmer, Küche, Schlafzimmer, Wohnzimmer).
- `sbyx/low-battery-level-detection-notification-for-all-battery-sensors.yaml` – **1** Instanz (Batterie unter 15%).

Vor einer späteren Wiederherstellung müssen die jeweiligen Blueprint-Dateien in der Zielinstallation vorhanden und kompatibel sein. Auch die verwendeten Entitäten, Helfer, Skripte, Integrationen und Dienste müssen existieren.

## Vertraulicher Webhook

Im historischen Export unter `Psychotherapie-Termine - Meldung vom Unraid-Browser.yaml` (nach GitHub-Vorbereitung: `Termine_Psychotherapie - Benachrichtigung - v1.0.yaml`) ist der ursprüngliche, vertrauliche `webhook_id` **nicht gespeichert**. Stattdessen lautet der Feldwert `!secret psychotherapie_termine_webhook_id`. Der ursprüngliche Wert wurde bewusst nicht nach GitHub übertragen oder in die Dokumentation aufgenommen.

Für einen eventuellen Import muss der Secret-Wert **außerhalb dieses Repositories** in einer sicheren `secrets.yaml` hinterlegt oder über einen sicheren Wiederherstellungsweg gesetzt werden. Ohne diesen Wert ist diese Automation nicht vollständig wiederherstellbar. **Kein** `secrets.yaml` und keine Tokens/Passwörter nach GitHub committen.

## HA-Einbindung (noch nicht umgesetzt)

Jede einzelne YAML-Datei ist eine Automation als Mapping, **keine** komplette `automation:`-Konfiguration. Ob und wie sie später eingebunden werden sollen, hängt vom gewählten HA-Einbindungsmodell ab (z. B. geeignetes `!include_dir_list` für Einzel-Mappings). Die bestehende HA-UI-Bearbeitbarkeit kann bei separat eingebundenem YAML eingeschränkt sein. Eine Umstellung ist hier **weder geplant noch durchgeführt**.

Siehe [STATUS.md](STATUS.md) für die vollständige Bestandsliste.
