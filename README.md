# HA-Automatisierung

Einmaliger, lesender Export der **26 Home-Assistant-Automatisierungen** vom **26.10.2026** in GitHub (21 aktiv, 5 deaktiviert). Jede Automation liegt als eigenes YAML-Mapping in `automations/`.

- **Quelle/führendes System:** die laufende Home-Assistant-Instanz und deren UI.
- **GitHub:** separate Ablage und Versionsverwaltung. **Keine automatische Synchronisierung.**
- Änderungen in diesem Repository bewirken **keine** Änderung an Home Assistant. Ein späterer Import, ein Automations-Reload, eine Umstellung von `configuration.yaml` oder ein HA-Neustart benötigen jeweils separate Prüfung und ausdrückliche Freigabe.
- IDs, Aliasse, Trigger, Bedingungen, Aktionen, Blueprint-Inputs und Modi stammen unverändert aus Home Assistant; **Ausnahme:** ein sensitiver `webhook_id` wurde durch eine Secret-Referenz ersetzt (siehe unten).
- Ein YAML-Export bildet den aktiv/deaktiviert-Status nicht in jedem Fall ab; der beobachtete Live-Status ist in [STATUS.md](STATUS.md) dokumentiert.
- **Nicht im Umfang:** Skripte, Szenen, Helfer, `configuration.yaml`, Blueprints als Dateien, HA-interne Registry-Einträge und Secrets.

## Dateinamen und HA-Aliasse

Grundsätzlich entspricht `automations/<HA-Alias>.yaml` exakt dem Alias. Fünf ausdrücklich genehmigte Ausnahmen vermeiden in Dateisystempfaden unzulässige Zeichen; die `alias`-Felder **innerhalb der YAML-Dateien bleiben unverändert**:

| Originalalias in Home Assistant | Dateiname in `automations/` |
| --- | --- |
| `Kinderzimmer Schreibtisch Strom Ein/Aus schalten` | `Kinderzimmer Schreibtisch Strom Ein-Aus schalten.yaml` |
| `Psychotherapie-Termine: Meldung vom Unraid-Browser` | `Psychotherapie-Termine - Meldung vom Unraid-Browser.yaml` |
| `Psychotherapie-Termine: Überwachung ausgefallen` | `Psychotherapie-Termine - Überwachung ausgefallen.yaml` |
| `Tür: Halb verschlossen bereinigen` | `Tür - Halb verschlossen bereinigen.yaml` |
| `Tür: Rückkehrmodus beim Verlassen` | `Tür - Rückkehrmodus beim Verlassen.yaml` |

## Blueprint-Abhängigkeiten

Sechs Automatisierungen verwenden bestehende Blueprints und speichern nur deren Referenz und Inputs. **Die Blueprint-Quelldateien sind nicht Teil dieses Exports:**

- `panhans/advanced_heating_control.yaml` – **5** Instanzen (Bad, Kinderzimmer, Küche, Schlafzimmer, Wohnzimmer).
- `sbyx/low-battery-level-detection-notification-for-all-battery-sensors.yaml` – **1** Instanz (Batterie unter 15%).

Vor einer späteren Wiederherstellung müssen die jeweiligen Blueprint-Dateien in der Zielinstallation vorhanden und kompatibel sein. Auch die verwendeten Entitäten, Helfer, Skripte, Integrationen und Dienste müssen existieren.

## Vertraulicher Webhook

In `Psychotherapie-Termine - Meldung vom Unraid-Browser.yaml` ist der ursprüngliche, vertrauliche `webhook_id` **nicht gespeichert**. Stattdessen lautet der Feldwert `!secret psychotherapie_termine_webhook_id`. Der ursprüngliche Wert wurde bewusst nicht nach GitHub übertragen oder in die Dokumentation aufgenommen.

Für einen eventuellen Import muss der Secret-Wert **außerhalb dieses Repositories** in einer sicheren `secrets.yaml` hinterlegt oder über einen sicheren Wiederherstellungsweg gesetzt werden. Ohne diesen Wert ist diese Automation nicht vollständig wiederherstellbar. **Kein** `secrets.yaml` und keine Tokens/Passwörter nach GitHub committen.

## HA-Einbindung (noch nicht umgesetzt)

Jede einzelne YAML-Datei ist eine Automation als Mapping, **keine** komplette `automation:`-Konfiguration. Ob und wie sie später eingebunden werden sollen, hängt vom gewählten HA-Einbindungsmodell ab (z. B. geeignetes `!include_dir_list` für Einzel-Mappings). Die bestehende HA-UI-Bearbeitbarkeit kann bei separat eingebundenem YAML eingeschränkt sein. Eine Umstellung ist hier **weder geplant noch durchgeführt**.

Siehe [STATUS.md](STATUS.md) für die vollständige Bestandsliste.
