# STATUS – Home Assistant Automatisierungen

## Tür_Schloss - Steuerung - v2.0: PR #9, entkoppelte Architektur (03.11.2026)

- **Stand:** ausschließlich GitHub-PR; kein Merge, keine HA-Änderungen.
  Die beiden bisherigen Tür-Automationen sind in HA weiter aktiv.
- **Hauptautomation:** `automations/Tür_Schloss - Steuerung - v2.0.yaml`,
  ID `tur_halb_verschlossen_bereinigen`, `mode: parallel`.
  Rückkehrmodus wird direkt gesetzt; Schlosszweig verwendet den
  nach HA-Dokumentation nicht wartenden Aufruf `script.turn_on`.
- **Exklusives neues Skript:** `scripts/Tür_Schloss - Korrektur - v2.0.yaml`,
  erwartete Entity-ID `script.tur_schloss_korrektur`, `mode: single`.
  Kein zweiter Skriptlauf während eines hängenden Schlossaufrufs.
- **Nachbesserung:** Zeitstempel und fünfminütiger Delay liegen\n  ausschließlich in den beiden Motorzweigen. Bei Sensorwechsel oder\n  unklarer Anwesenheit wird kein Zweig gewählt: weder Motorbefehl\n  noch neuer Zeitstempel noch unnötige fünfminütige Sperre.\n  Statische Regression: \`tests/test_tuer_schloss_v2.py\` (Python + PyYAML).\n- **Sperre:** persistenter `input_datetime.tur_schloss_letzte_korrektur`
  mindestens 300 Sekunden ab Versuchsbeginn; nach erfolgreichem
  Motor-Serviceaufruf zusätzliche fünfminütige Exklusivität. Kein
  Motorbefehl bei fehlendem/ungültigem Helfer, unklarem Anwesenheits-
  oder nicht mehr zutreffendem Sensorzustand.
- **Nicht garantiert:** geräteweite Sperre gegenüber anderen Aufrufern;
  exakte physische Motorfertigstellung, HA-Neustart während laufendem
  Motorbefehl, Uhrzeitsprünge und Triggerzustellung bei Überlast.
- **HA-Voraussetzungen:** Skript und Datum-Uhrzeit-Helfer existieren
  noch nicht in HA. Externe Verbraucher der alten Rückkehrmodus-ID
  prüfen; Backups, kontrollierte Migration und Rollback erforderlich.
- **Prüfstatus:** HA-Skriptaufruf-Semantik anhand offizieller Dokumentation
  geprüft; statische YAML-/Diff-Prüfung im GitHub-Branch. Keine reale
  HA-Konfigurationsvalidierung oder Motor-/Fehlertests.
- **Freigabegrenzen:** Kein Merge, keine HA-Live-Änderung, kein
  Reload/Neustart und keine Änderungen anderer Repositories.
  Siehe README für die ausführliche Fehler- und Migrationsmatrix.

## 20 weitere Aliasse – GitHub-PR-Vorbereitung (03.11.2026, HA unverändert)

- **GitHub:** Branch `docs/automation-alias-migration-20-v1.0-20261103` bereitet ausschließlich die 20 Alias-/Dateinamenpaare unten vor. Die fünf historischen Ausnahmen sind bereits abgeschlossen, daher weiterhin 25 YAML-Automationen insgesamt. `v1.0` bleibt bei reiner Namensänderung bestehen.
- **Live-Prüfung:** Vor dem Branch-Abgleich hatten die 20 HA-Automationen **16 aktiv / 4 deaktiviert**. Ihre stabilen `id`-Werte und HA-Entity-IDs wurden abgeglichen. Diese GitHub-Arbeit ändert weder HA-Konfigurationen noch Zustände.
- **Blueprints:** `AHC` = `panhans/advanced_heating_control.yaml` (5); `Battery` = `sbyx/low-battery-level-detection-notification-for-all-battery-sensors.yaml` (1). Pfade und Inputs unverändert.
- **Grenzen:** Nur YAML-`alias` und identische YAML-Dateinamen werden geändert. IDs, Trigger, Bedingungen, Aktionen, Modi, Referenzen, Secrets und Blueprint-Inputs erhalten. Vor HA-Live-Änderungen sind eine gesonderte ausdrückliche Freigabe, frische Einzelbackups, Abhängigkeitsprüfung und Live-Nachprüfung erforderlich. Kein GitHub-Merge, HA-Import, Reload/Neustart, Aktivieren/Deaktivieren oder Gerätedienstaufruf in diesem Auftrag.
- **Parallelität:** PR #9 ändert Tür-/Schloss-YAML-Dateien sowie `README.md` und `STATUS.md`. Es werden keine Tür-Dateien bearbeitet; Dokumentationskonflikte vor einem späteren Merge separat prüfen.

| Alter Live-Alias | Vorgesehener GitHub-Alias | Konfigurations-`id` | HA-Entity-ID (unverändert) | Zustand vor PR | Blueprint |
| --- | --- | --- | --- | --- | --- |
| `Advanced Heating Control Bad` | `Bad_Heizung - Regelung - v1.0` | `1709559684103` | `automation.advanced_heating_control_wohn_essecke` | Aus | AHC |
| `Advanced Heating Control Kinderzimmer` | `Kinderzimmer_Heizung - Regelung - v1.0` | `1774602715251` | `automation.advanced_heating_control_kinderzimmer` | Aus | AHC |
| `Advanced Heating Control Küche` | `Küche_Heizung - Regelung - v1.0` | `1774602460979` | `automation.advanced_heating_control_kuche` | Aus | AHC |
| `Advanced Heating Control Schlafzimmer` | `Schlafzimmer_Heizung - Regelung - v1.0` | `1709559417153` | `automation.advanced_heating_control_bosse2` | Aus | AHC |
| `Advanced Heating Control Wohnzimmer` | `Wohnzimmer_Heizung - Regelung - v1.0` | `1709559521242` | `automation.neue_automatisierung_kinderzimmer` | An | AHC |
| `Bad Licht` | `Bad_Licht - Steuerung - v1.0` | `1779173002432` | `automation.bad_licht` | An | — |
| `Batterie unter 15%` | `Batterien_Unter15Prozent - Benachrichtigung - v1.0` | `1699862250115` | `automation.low_battery_level_detection_notification_for_all_battery_sensors` | An | Battery |
| `Heizung – Fenstersperre` | `Heizung_Fenster - Sperre - v1.0` | `1791137949909` | `automation.heizung_fenstersperre` | An | — |
| `Heizzeit – Kalender abgleichen` | `Heizzeit_Kalender - Abgleich - v1.0` | `1711096118619` | `automation.heizzeit_an` | An | — |
| `Küche LED Unterschrank Spüle` | `Küche_Unterschranklicht - Steuerung - v1.0` | `1774346287745` | `automation.kuche_led_unterschrank_spule` | An | — |
| `Morgenroutine Nachrichten vorbereiten` | `Morgenroutine_Nachrichten - Vorbereitung - v1.0` | `1791441985433` | `automation.morgenroutine_nachrichten_vorbereiten` | An | — |
| `Morgenroutine bei Abwesenheit stoppen` | `Morgenroutine_Abwesenheit - Stopp - v1.0` | `1791445616054` | `automation.morgenroutine_bei_abwesenheit_stoppen` | An | — |
| `Schlafzimmer Bettlicht` | `Schlafzimmer_Bettlicht - Steuerung - v1.0` | `1781854198711` | `automation.schlafzimmer_bettlicht_an` | An | — |
| `Vertretungsplan 7b – Sensor nach Abruf aktualisieren` | `Vertretungsplan_7b - Sensoraktualisierung - v1.0` | `1788759504227` | `automation.vertretungsplan_7b_sensor_nach_abruf_aktualisieren` | An | — |
| `Wand Licht Sonnenuntergang` | `Wohnzimmer_Wandlicht_Sonnenuntergang - Steuerung - v1.0` | `1775222859163` | `automation.wand_licht_sonnenuntergang` | An | — |
| `Wohnzimmer Diffusor – 19–21 Uhr bei Anwesenheit` | `Wohnzimmer_Diffusor_Zeitfenster - Steuerung - v1.0` | `1792962182389` | `automation.wohnzimmer_diffusor_19_21_uhr_bei_anwesenheit` | An | — |
| `Wohnzimmer Diffusor – Licht immer aus` | `Wohnzimmer_Diffusor_Licht - Abschaltung - v1.0` | `1792962207736` | `automation.wohnzimmer_diffusor_licht_immer_aus` | An | — |
| `Wohnzimmer Diffusor – Manueller Start maximal 60 Minuten` | `Wohnzimmer_Diffusor_Manuell - Zeitbegrenzung - v1.0` | `1792963203308` | `automation.wohnzimmer_diffusor_manueller_start_maximal_60_minuten` | An | — |
| `Wohnzimmer Lichtschalter Bilder` | `Wohnzimmer_Bilderschalter - Steuerung - v1.0` | `1785686659390` | `automation.wohnzimmer_lichtschalter_bilder` | An | — |
| `Wohnzimmer Wand Licht` | `Wohnzimmer_Wandlicht_Schalter - Steuerung - v1.0` | `1780302639025` | `automation.wohnzimmer_wand_licht` | An | — |

## Namensmigration – fünf historische Alias-Ausnahmen (GitHub und HA-Live abgeschlossen, 02.11.2026)

- **Abschluss:** Die fünf beim Export vom 26.10.2026 geschützten Alias-/Dateinamen-Ausnahmen wurden gemäß `Bereich_Objekt[_Variante] - Typ - v1.0` einmalig umbenannt. GitHub- und HA-Live-Umsetzung wurden **getrennt ausdrücklich freigegeben**. Keine funktionale Versionserhöhung; die historischen Ausgangsnamen bleiben im Exportinventar dieses Dokuments und in der README-Ausnahmentabelle erhalten.
- **GitHub:** [PR #7 – fünf geschützte HA-Alias-Ausnahmen zur Namensmigration vorbereiten](https://github.com/fab242/HA-Automatisierung/pull/7) wurde am **02.11.2026 um 07:15:51 MEZ** nach `main` gemergt; Merge-Commit `fffd101e00d4ce82d27d758f286eca63d4781a34`. Die fünf YAML-Dateien wurden jeweils in `automations/<neuer HA-Alias>.yaml` umbenannt; inhaltlich änderte sich ausschließlich ihr `alias`-Feld. GitHub-`main` enthält weiterhin **25** Automations-YAML-Dateien. README dokumentiert die historischen Export-Ausnahmen.
- **HA-Live-Umstellung am 02.11.2026:** Nach separater HA-Freigabe wurden die `alias`-Felder der **fünf bestehenden** Automationen nacheinander in Home Assistant geändert. Bestehende Konfigurations-`id`-Werte, Entity-IDs, Trigger, Bedingungen, Aktionen, Modi und Referenzen einschließlich der vertraulichen Webhook-Konfiguration blieben unverändert. Kein Import aus GitHub; GitHub synchronisiert nicht automatisch mit HA.

| Neuer HA-Alias (= YAML-Dateistamm in GitHub) | Beibehaltene Automations-ID | Unveränderte HA-Entity-ID | HA-Aktivierung nach der Migration |
| --- | --- | --- | --- |
| `Kinderzimmer_Schreibtisch - Steuerung - v1.0` | `1776240192114` | `automation.kinderzimmer_schreibtisch_strom_ein_aus_schalten` | Aktiv |
| `Termine_Psychotherapie - Benachrichtigung - v1.0` | `1792490050144` | `automation.psychotherapie_termine_meldung_vom_unraid_browser` | Deaktiviert |
| `Termine_Psychotherapie - Überwachung - v1.0` | `1792490059859` | `automation.psychotherapie_termine_uberwachung_ausgefallen` | Deaktiviert |
| `Tür_Schloss - Korrektur - v1.0` | `tur_halb_verschlossen_bereinigen` | `automation.tur_halb_verschlossen_bereinigen` | Aktiv |
| `Tür_Rückkehrmodus - Steuerung - v1.0` | `tur_ruckkehrmodus_beim_verlassen` | `automation.tur_ruckkehrmodus_beim_verlassen` | Aktiv |

- **Sicherung:** Vor **jeder** HA-Änderung wurde am 02.11.2026 eine neue HA-Einzelsicherung angelegt, wieder eingelesen und mit der jeweiligen unveränderten Live-Vorher-Konfiguration verglichen (**5/5**). Die Sicherungen verbleiben in HA und enthalten gegebenenfalls vertrauliche Konfigurationswerte; nichts davon wurde nach GitHub übertragen.
- **Prüfergebnis:** Unmittelbar nach jeder Umbenennung wurden Zielalias, unveränderte vollständige Restkonfiguration, ID, Entity-ID und Aktivierungszustand lesend kontrolliert (**5/5 erfolgreich**). Eine weitere gemeinsame HA-Prüfung bestätigte alle fünf Aliasse und die unveränderte Verteilung **3 aktiv / 2 deaktiviert**. Es wurden keine manuellen Automationsaktionen, Schloss-/Steckdosenbefehle oder gesonderten Reload-/Neustartbefehle ausgeführt; physische Funktionstests waren nicht Bestandteil dieser reinen Namensmigration.
- **Grenzen / offene Risiken:** Automationslogik und physische Wirkung wurden nicht erneut aktiv getestet. Externe Verbraucher (insbesondere interne Node-RED-Flows, andere Anwendungen oder Bezüge auf bisherige Anzeigenamen) sind nicht vollständig ausgeschlossen; bei der überprüften HA-Konfigurations- und Dashboard-Suche wurden keine zusätzlichen direkten Verbraucher der fünf alten Entity-IDs gefunden. Die Tür-Automationen behalten ihre bestehende sicherheitsrelevante Funktion; der Nachweis betrifft die Aliasänderung, nicht eine neue Verhaltensvalidierung. Während einer späteren lesenden Zustandsabfrage meldete die Tür-Schloss-Korrektur zeitweise einen laufenden Ablauf (`current: 1`); daraus wurde weder ein Fehler noch ein neuer Funktionstest abgeleitet.
- **Dokumentationsgrenze:** `README.md` beschreibt die damalige GitHub-Vorbereitung noch historisch. Eine etwaige redaktionelle Aktualisierung dort bedarf eigener Planung und Freigabe. Diese Abschlussaktualisierung betrifft ausschließlich `STATUS.md` auf einem neuen Branch mit Pull Request; **kein weiterer HA-Eingriff und kein Merge dieses Dokumentations-PRs nach `main`** sind dadurch freigegeben.

## Bad Licht – GitHub-Zusammenführung und HA-Live-Umstellung abgeschlossen (01.11.2026)

**Aktueller Stand:** Die zuvor getrennten Bad-Licht-Automatisierungen wurden zu einer gemeinsamen Steuerung zusammengeführt. Die Live-Umstellung ist erfolgt und die Funktion wurde durch den Nutzer am 01.11.2026 ausdrücklich **als funktional bestätigt**. Die nachstehende Inventartabelle ist dagegen ausschließlich die **historische HA-Bestandsaufnahme vom 26.10.2026**; sie beschreibt nicht den aktuellen GitHub-Dateibestand oder HA-Aktivierungsstatus.

- **GitHub:** [PR #4 – Bad Licht synchronisieren](https://github.com/fab242/HA-Automatisierung/pull/4) wurde am 01.11.2026 um 17:00:36 UTC (18:00:36 MEZ) nach `main` gemergt; Merge-Commit `c7fdb1ff842c16e81eb24eddddf3c1e0ad32dc1f`. In `main` liegen nun **25** statt ursprünglich 26 einzelne Automatisierungs-YAML-Dateien.
- **Gemeinsame Automation:** `Bad Licht` (`automation.bad_licht`), ID `1779173002432`, Datei `automations/Bad Licht.yaml`. Der ursprüngliche MQTT-Wandschalter-Trigger `single_up` und der frühere Funkbutton-Trigger `single` sind beide enthalten. Die frühere Datei `automations/Bad Licht Button.yaml` wurde mit PR #4 aus GitHub entfernt.
- **Schaltprinzip:** `switch.bad_licht_wandschalter_up` ist führend, `switch.bad_licht_spiegel_outlet` folgt. Abgleich nach Schaltzustandsänderungen, bei HA-Start und minütlich. Explizite `switch.turn_on`-/`switch.turn_off`-Befehle statt `switch.toggle`, Modus `queued` mit `max: 20`; `switch.bad_smart_switch` ist aus der neuen Steuerung ausgeschlossen.
- **Live-HA-Status, am 01.11.2026 lesend geprüft:** `Bad Licht` (`automation.bad_licht`) **aktiv**. Die frühere `Bad Licht Button` (`automation.bad_licht_button`, ID `1780301239401`) **deaktiviert, aber nicht gelöscht**. Die Live-Änderung wurde zuvor gesondert freigegeben; GitHub synchronisiert nicht automatisch mit HA.
- **Absicherung:** Beide früheren HA-Automatisierungskonfigurationen wurden vor der Änderung separat gesichert und die Bearbeitungs-Backups überprüft. Ein Rollback war nicht nötig.
- **Funktionstests:** Vorab YAML-Prüfung und 48 modellierte Zustandsfälle; danach Live-HA-Tests mit Ein-/Aus-Befehlen und erfolgreicher automatischer Nachführung eines gezielt abweichenden Spiegellichtzustands. Der Nutzer meldete bei manuellen Tastentests gemeinsames Schalten der beiden Leuchten und erklärte die Funktion für in Ordnung.
- **Offene Beobachtung – HA-Zustandsrückmeldung:** Die letzten lesenden Abfragen vom 01.11.2026 meldeten für beide Schalter weiterhin `off` mit `last_changed` um 18:57 Uhr MEZ, obwohl beim manuellen Abschlusstest das Einschalten beschrieben wurde. Die Diskrepanz ist nicht abschließend diagnostiziert. Die positive Nutzerbestätigung ersetzt keinen Nachweis zur Aktualität der HA-Rückmeldungen; es wurden dafür keine weiteren Änderungen vorgenommen.
- **Grenzen:** Bei Funk- oder Relaislatenz, Verbindungsproblemen oder Geräten, die `unknown`/`unavailable` melden, ist eine physisch jederzeit exakt gleiche Schaltstellung nicht absolut garantierbar.
- **Diese Dokumentationsaktualisierung:** Ausschließlich `STATUS.md` auf einem separaten Branch/PR. Weder ein weiterer HA-Eingriff noch ein automatischer Merge nach `main` sind Bestandteil dieser Änderung.

---

## Historischer Exportstand vom 26.10.2026

**Erfassung:** 26.10.2026 · **Quelle:** Home Assistant (lesender Einzelabruf) · **Ziel:** `fab242/HA-Automatisierung`.

- **26** Automatisierungen am 26.10.2026 erfasst und als Einzel-YAML-Dateien exportiert; nach PR #4 enthält GitHub `main` **25**.
- **21** zur Erfassung in HA aktiv; **5** in HA deaktiviert.
- Bestehende HA-IDs und Aliasse beibehalten; 5 genehmigte Dateinamens-Ausnahmen.
- **6** nutzen Blueprints; diese Abhängigkeiten sind in `README.md` dokumentiert.
- **1** vertraulicher Webhook-Wert wurde nicht exportiert, sondern durch `!secret psychotherapie_termine_webhook_id` ersetzt.
- **Beim ursprünglichen Export am 26.10.2026 blieb HA unverändert.** Die oben dokumentierte, eigens freigegebene Live-Umstellung erfolgte am 01.11.2026.
- **Historischer Exportablauf:** Änderungen wurden über Arbeitsbranch und PR vorbereitet. PR #4 wurde inzwischen nach `main` gemergt; ein neuer Dokumentations-PR benötigt eine separate Mergefreigabe.

## Inventar und Aktivierungsstatus (historische Momentaufnahme vom 26.10.2026)

Die folgenden Aktivierungszustände, HA-Aliasse und historisch beschrifteten Dateinamen dokumentieren **nur den Stand vom 26.10.2026**, nicht den heutigen HA- oder GitHub-Zustand; die fünf angepassten Dateilinks verweisen im Migrations-Branch auf die neuen YAML-Pfade. Seit PR #4 existiert die Datei `Bad Licht Button.yaml` im Repo nicht mehr; die gleichnamige HA-Automation wurde deaktiviert. Kein dauerhafter Sync.

| HA-Alias | HA-Entity-ID | Status in HA | GitHub-Datei |
| --- | --- | --- | --- |
| Advanced Heating Control Bad | `automation.advanced_heating_control_wohn_essecke` | Deaktiviert | [`Advanced Heating Control Bad.yaml`](<automations/Advanced Heating Control Bad.yaml>) |
| Advanced Heating Control Kinderzimmer | `automation.advanced_heating_control_kinderzimmer` | Aktiv | [`Advanced Heating Control Kinderzimmer.yaml`](<automations/Advanced Heating Control Kinderzimmer.yaml>) |
| Advanced Heating Control Küche | `automation.advanced_heating_control_kuche` | Deaktiviert | [`Advanced Heating Control Küche.yaml`](<automations/Advanced Heating Control Küche.yaml>) |
| Advanced Heating Control Schlafzimmer | `automation.advanced_heating_control_bosse2` | Deaktiviert | [`Advanced Heating Control Schlafzimmer.yaml`](<automations/Advanced Heating Control Schlafzimmer.yaml>) |
| Advanced Heating Control Wohnzimmer | `automation.neue_automatisierung_kinderzimmer` | Aktiv | [`Advanced Heating Control Wohnzimmer.yaml`](<automations/Advanced Heating Control Wohnzimmer.yaml>) |
| Bad Licht | `automation.bad_licht` | Aktiv | [`Bad Licht.yaml`](<automations/Bad Licht.yaml>) |
| Bad Licht Button | `automation.bad_licht_button` | Aktiv (historisch) | `Bad Licht Button.yaml` (historisch; seit PR #4 entfernt) |
| Batterie unter 15% | `automation.low_battery_level_detection_notification_for_all_battery_sensors` | Aktiv | [`Batterie unter 15%.yaml`](<automations/Batterie unter 15%.yaml>) |
| Heizung – Fenstersperre | `automation.heizung_fenstersperre` | Aktiv | [`Heizung – Fenstersperre.yaml`](<automations/Heizung – Fenstersperre.yaml>) |
| Heizzeit – Kalender abgleichen | `automation.heizzeit_an` | Aktiv | [`Heizzeit – Kalender abgleichen.yaml`](<automations/Heizzeit – Kalender abgleichen.yaml>) |
| Kinderzimmer Schreibtisch Strom Ein/Aus schalten | `automation.kinderzimmer_schreibtisch_strom_ein_aus_schalten` | Aktiv | [`Kinderzimmer Schreibtisch Strom Ein-Aus schalten.yaml`](<automations/Kinderzimmer_Schreibtisch - Steuerung - v1.0.yaml>) |
| Küche LED Unterschrank Spüle | `automation.kuche_led_unterschrank_spule` | Aktiv | [`Küche LED Unterschrank Spüle.yaml`](<automations/Küche LED Unterschrank Spüle.yaml>) |
| Morgenroutine bei Abwesenheit stoppen | `automation.morgenroutine_bei_abwesenheit_stoppen` | Aktiv | [`Morgenroutine bei Abwesenheit stoppen.yaml`](<automations/Morgenroutine bei Abwesenheit stoppen.yaml>) |
| Morgenroutine Nachrichten vorbereiten | `automation.morgenroutine_nachrichten_vorbereiten` | Aktiv | [`Morgenroutine Nachrichten vorbereiten.yaml`](<automations/Morgenroutine Nachrichten vorbereiten.yaml>) |
| Psychotherapie-Termine: Meldung vom Unraid-Browser | `automation.psychotherapie_termine_meldung_vom_unraid_browser` | Deaktiviert | [`Psychotherapie-Termine - Meldung vom Unraid-Browser.yaml`](<automations/Termine_Psychotherapie - Benachrichtigung - v1.0.yaml>) |
| Psychotherapie-Termine: Überwachung ausgefallen | `automation.psychotherapie_termine_uberwachung_ausgefallen` | Deaktiviert | [`Psychotherapie-Termine - Überwachung ausgefallen.yaml`](<automations/Termine_Psychotherapie - Überwachung - v1.0.yaml>) |
| Schlafzimmer Bettlicht | `automation.schlafzimmer_bettlicht_an` | Aktiv | [`Schlafzimmer Bettlicht.yaml`](<automations/Schlafzimmer Bettlicht.yaml>) |
| Tür: Halb verschlossen bereinigen | `automation.tur_halb_verschlossen_bereinigen` | Aktiv | [`Tür - Halb verschlossen bereinigen.yaml`](<automations/Tür_Schloss - Korrektur - v1.0.yaml>) |
| Tür: Rückkehrmodus beim Verlassen | `automation.tur_ruckkehrmodus_beim_verlassen` | Aktiv | [`Tür - Rückkehrmodus beim Verlassen.yaml`](<automations/Tür_Rückkehrmodus - Steuerung - v1.0.yaml>) |
| Vertretungsplan 7b – Sensor nach Abruf aktualisieren | `automation.vertretungsplan_7b_sensor_nach_abruf_aktualisieren` | Aktiv | [`Vertretungsplan 7b – Sensor nach Abruf aktualisieren.yaml`](<automations/Vertretungsplan 7b – Sensor nach Abruf aktualisieren.yaml>) |
| Wand Licht Sonnenuntergang | `automation.wand_licht_sonnenuntergang` | Aktiv | [`Wand Licht Sonnenuntergang.yaml`](<automations/Wand Licht Sonnenuntergang.yaml>) |
| Wohnzimmer Diffusor – 19–21 Uhr bei Anwesenheit | `automation.wohnzimmer_diffusor_19_21_uhr_bei_anwesenheit` | Aktiv | [`Wohnzimmer Diffusor – 19–21 Uhr bei Anwesenheit.yaml`](<automations/Wohnzimmer Diffusor – 19–21 Uhr bei Anwesenheit.yaml>) |
| Wohnzimmer Diffusor – Licht immer aus | `automation.wohnzimmer_diffusor_licht_immer_aus` | Aktiv | [`Wohnzimmer Diffusor – Licht immer aus.yaml`](<automations/Wohnzimmer Diffusor – Licht immer aus.yaml>) |
| Wohnzimmer Diffusor – Manueller Start maximal 60 Minuten | `automation.wohnzimmer_diffusor_manueller_start_maximal_60_minuten` | Aktiv | [`Wohnzimmer Diffusor – Manueller Start maximal 60 Minuten.yaml`](<automations/Wohnzimmer Diffusor – Manueller Start maximal 60 Minuten.yaml>) |
| Wohnzimmer Lichtschalter Bilder | `automation.wohnzimmer_lichtschalter_bilder` | Aktiv | [`Wohnzimmer Lichtschalter Bilder.yaml`](<automations/Wohnzimmer Lichtschalter Bilder.yaml>) |
| Wohnzimmer Wand Licht | `automation.wohnzimmer_wand_licht` | Aktiv | [`Wohnzimmer Wand Licht.yaml`](<automations/Wohnzimmer Wand Licht.yaml>) |

## Vor einer späteren Wiederherstellung

1. Zielsystem, Version, YAML-Einbindungsmodell und mögliche Doppel-IDs prüfen.
2. Beide benötigten Blueprint-Dateien installieren/prüfen; referenzierte Entitäten, Helfer, Skripte und Dienste prüfen.
3. Secret `psychotherapie_termine_webhook_id` sicher und außerhalb von GitHub zur Verfügung stellen.
4. Bestehenden Aktivierungsstatus berücksichtigen, bevor ggf. Automatisierungen geladen werden.
5. Konfiguration vor einem **separat freizugebenden** Live-Import prüfen. Dieser Export alleine verändert HA nicht.

## GitHub-Dokumentation – PR #2 (Prüfstand 29.10.2026)

- **Pull Request:** [#2 – lokale Agentenregeln und GitHub-Übergabe v1.2.1](https://github.com/fab242/HA-Automatisierung/pull/2).
- **Bestätigter Merge:** 28.10.2026, 18:28:58 UTC (19:28:58 MEZ), durch den GitHub-Account `fab242` nach `main`.
- **Merge-Commit:** `d4c8b3d5b6188371cb4ef97f974577787abee812`.
- **Änderungsumfang:** Ausschließlich `AGENTS.md` und `CLAUDE.md` neu hinzugefügt; insgesamt 91 hinzugefügte Zeilen, keine Löschungen. Die 26 Automatisierungs-YAML-Dateien blieben unverändert.
- **Freigabenachweis:** Bei der lesenden GitHub-Prüfung vom 29.10.2026 war keine gesonderte ausdrückliche Mergefreigabe in der PR-Beschreibung, den Kommentaren, Reviews oder dem GitHub-Ereignisverlauf dokumentiert. Die ursprüngliche PR-Beschreibung schloss einen Merge ohne separate Freigabe ausdrücklich aus.
- **Einordnung:** Der Merge ist technisch bestätigt. Ob eine separate Freigabe außerhalb von GitHub erteilt wurde, lässt sich anhand der geprüften GitHub-Daten nicht feststellen. Ein fehlender GitHub-Nachweis ist kein Beleg dafür, dass keine Freigabe erteilt wurde.
- **Home Assistant:** Dieser Vorgang betrifft ausschließlich GitHub-Dokumentation. Er bestätigt weder eine HA-Synchronisierung noch einen Live-Eingriff oder eine Freigabe hierfür.
