# HA-Automatisierung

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
