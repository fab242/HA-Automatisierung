# HA-Automatisierung

## Geplante Tür-Zusammenlegung v2.0 (PR-Entwurf, 03.11.2026)

Die beiden bisherigen Automationen `Tür_Schloss - Korrektur - v1.0` und
`Tür_Rückkehrmodus - Steuerung - v1.0` werden **nur im GitHub-Arbeitsbranch**
durch `automations/Tür_Schloss - Steuerung - v2.0.yaml` ersetzt.
**In Home Assistant bleiben die beiden bisherigen Automationen unverändert aktiv.**
Ein GitHub-Merge ist kein HA-Deployment.

- Übernommene ID: `tur_halb_verschlossen_bereinigen`; die bisherige
  HA-Entity-ID `automation.tur_halb_verschlossen_bereinigen` darf bei der
  späteren Umstellung nicht ungeprüft verändert werden.
- Die zweite ID `tur_ruckkehrmodus_beim_verlassen` entfällt erst nach
  separater HA-Migrationsfreigabe und Verbraucherprüfung.
- Zwei Trigger-IDs verzweigen auf Rückkehrmodus bzw. Schlosskorrektur.
  `mode: queued` serialisiert die Abläufe; es gibt **keinen** fünfminütigen
  `delay`, der den Rückkehrmodus blockiert.
- **Zusätzliche HA-Voraussetzung:** ein persistenter Datum-und-Uhrzeit-Helfer
  `input_datetime.tur_schloss_letzte_korrektur`. Vor Aktivierung in HA
  gesondert freigegeben anlegen und auf einen Zeitpunkt **mindestens fünf
  Minuten in der Vergangenheit** initialisieren. Ohne gültigen Helferwert
  führt der neue Schlosszweig bewusst keinen Motorbefehl aus.
- Der Zeitstempel wird **vor** dem Motorbefehl geschrieben; dies vermeidet
  sofortige Wiederholungen auch bei fehlgeschlagenen Schlossbefehlen.
  Im Gegensatz zur bisherigen Automation beginnt die Sperrzeit unmittelbar
  vor dem Motorbefehl statt nach dessen Abschluss. Eine dauerhafte
  Schlossfehlerbehandlung ist damit nicht implementiert.
- Der Rückkehrmodus bleibt `input_boolean.tur_ruckkehrmodus`; das
  HomeKit-Template und `script.tur_steuern_home` werden nicht geändert.
- `max: 25` begrenzt die Warteschlange; bei Überlauf erfolgt eine Warnung.
  Hohe Ereignisraten können den Rückkehrmodus trotzdem verzögern.
- Vor HA-Umstellung: vollständige Sicherung, Entity-ID-Verbraucher
  (auch Node-RED/HomeKit) prüfen, beide Zweige und Gleichzeitigkeit testen,
  neuen Helfer prüfen, alten Automationen erst kontrolliert deaktivieren,
  dann neue aktivieren. Für jede HA-Live-Aktion ist eine **eigene ausdrückliche
  Freigabe** erforderlich. Kein automatischer Import oder Reload.
- Rollback: neue Automation in HA deaktivieren, alte Konfigurationen und
  Aktivierungszustände aus Sicherung wiederherstellen; Helfer nicht
  ungeprüft löschen.


### Sicherheitsprüfung und HA-Migrationsvoraussetzungen (PR #9, Nachbesserung)

**Abweichung zur bisherigen v1.0:** Die alte `mode: single`-Automation
wartet nach dem Schloss-Serviceaufruf fünf Minuten; v2.0 setzt den
Zeitstempel **vor** dem Serviceaufruf und sperrt 300 Sekunden ab diesem
Zeitpunkt. Ein langer oder hängender Serviceaufruf kann die
Rückkehrmodus-Aktion wegen `mode: queued` verzögern; die neue Logik ist
deshalb **nicht unter allen Fehlerbedingungen zeitlich unabhängig**.
Es gibt keinen vollständigen Schutz gegen anderweitig (Skript, HomeKit,
manuell) ausgelöste Schlossbefehle.

**Fail-safe-Regeln:** Nur bei weiterhin `on` stehendem
`binary_sensor.wohnungstur_halb_verschlossen` wird korrigiert.
Bei `unknown`/`unavailable` der Anwesenheit wird weder verriegelt noch
entriegelt. Andere valide Nicht-`home`-Zustände führen wie bisher zum
Verriegeln. Bei fehlendem/ungültigem oder in der Zukunft liegendem
Zeitstempel wird kein Motorbefehl ausgeführt. Bei Fehler des
`input_datetime.set_datetime` darf der nachfolgende Schlossbefehl
nicht ausgeführt werden; die Standard-HA-Fehlerbehandlung ist dafür
Voraussetzung. Fehler des Motorbefehls führen nicht zu einer
sofortigen Wiederholung, weil die Sperre vorher geschrieben wurde.
Nach Neustart ist der Zeitstempel persistent, ein laufender
`for: 30 seconds`-Trigger jedoch nicht über den Neustart hinweg
garantiert. Eine Warteschlange von maximal 25 Läufen kann überlaufen.

**HA-Umstellung – erst nach gesonderter ausdrücklicher Freigabe:**
1. HA-Konfiguration beider Alt-Automationen und Aktivierungszustände
   sichern; Sicherung lesend verifizieren. Externe Referenzen auf die
   entfallende ID `automation.tur_ruckkehrmodus_beim_verlassen`
   (insbesondere Node-RED/HomeKit) prüfen.
2. Datum-und-Uhrzeit-Helfer `input_datetime.tur_schloss_letzte_korrektur`
   gesondert freigegeben anlegen, initialisieren und gültigen Zustand
   nachweisen; keine zeitliche Zukunft, mindestens 300 Sekunden zurück.
3. Neue Automation mit gleicher Schloss-ID ohne doppelte ID vorbereiten,
   HA-Konfigurationsprüfung durchführen und beide Alt-Automationen
   kontrolliert deaktivieren. Neue Automation erst danach aktivieren.
   `automation.tur_halb_verschlossen_bereinigen` als bestehende
   Entity-ID prüfen; die zweite Entity-ID fällt erst nach Verbraucherprüfung weg.
4. Nur mit eigener HA-Testfreigabe: Rückkehrmodus bei Verlassen, Sensor
   30 Sekunden `on`, Anwesenheit zuhause/abwesend/unknown, erneutes
   Ereignis vor/nach 300 Sekunden, Fehler des Helfers, Neustart,
   gleichzeitige Ereignisse, Warteschlangen-Überlauf und realen
   Motorlauf kontrolliert prüfen. Keine künstlichen Schlossbefehle ohne
   Freigabe.
5. Bei Fehler: neue Automation deaktivieren, gesicherte alte
   Konfigurationen und Aktivierungszustände wiederherstellen und
   erst nach Prüfung reaktivieren. Helfer zunächst erhalten.
   HA-Reload, Neustart und Löschung benötigen eigene Freigabe.

**Prüfgrenzen:** GitHub-Diff und YAML-Struktur können lesend geprüft
werden. Eine reale HA-Konfigurationsprüfung mit der neuen Automation
und Motor-/Parallelitäts-/Neustarttests sind noch **nicht durchgeführt**.
Vor einem Merge sind diese Restrisiken zu bewerten; GitHub-Merge
installiert die Automation nicht in HA.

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
