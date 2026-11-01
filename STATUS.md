# STATUS – Home Assistant Automatisierungen

## Vorgeschlagene Konsolidierung „Bad Licht“ – 01.11.2026 (nur Arbeitsbranch)

**Geltungsbereich:** Dieser Abschnitt dokumentiert einen noch nicht nach `main` gemergten Änderungsvorschlag. Die nachfolgende Inventartabelle ist weiterhin die **historische HA-Bestandsaufnahme vom 26.10.2026** und darf nicht als aktueller GitHub-Dateibestand verstanden werden.

- Ziel-Automatisierung: `Bad Licht` / `1779173002432`, Datei `automations/Bad Licht.yaml` (bestehende ID und Alias bleiben erhalten).
- Eingegliederte Automation: `Bad Licht Button` / `1780301239401`; ihre Datei `automations/Bad Licht Button.yaml` entfällt auf diesem Branch. Der Funkbutton-Trigger `single` wird von `Bad Licht` übernommen.
- Vorhandener Wandschalter-Trigger `single_up` bleibt erhalten. Auslöser zusätzlich: Schaltzustandswechsel beider Ausgänge, Home-Assistant-Start und minütlicher Abgleich.
- Ausgänge: `switch.bad_licht_wandschalter_up` (führend) und `switch.bad_licht_spiegel_outlet` (folgend). Der zuvor von „Bad Licht Button“ bediente, während der Planung nicht verfügbare `switch.bad_smart_switch` ist ausdrücklich **nicht mehr** in der Steuerung enthalten.
- Bei Funkbutton-Druck werden beide Ausgänge ausdrücklich ein- oder ausgeschaltet, abhängig vom Zustand des Wandschalters. Bei externen Zustandsschwankungen wird nur der Spiegel an den Wandschalter angepasst; keine `switch.toggle`-Aktion. Unbekannte/nicht verfügbare Zustände lösen keine unkontrollierte Schaltung aus.
- `mode: queued` mit maximal 20 Vorgängen, kurzer Entprell-/Zustandsverzögerung für den Wandschalter-Event und bis zu 3 Sekunden Warten auf die Wall-Relay-Zustandsbestätigung bei Funkbutton-Druck.
- Erwarteter GitHub-Dateibestand **nach Merge**: 25 Automatisierungs-YAML-Dateien (ursprünglich 26). Ein Merge ist **nicht** freigegeben.
- **Prüfungen:** YAML lokal mit PyYAML erfolgreich geparst; Schlüssel/Trigger-IDs/Ausgänge und fehlende `toggle`-Befehle geprüft; 48 modellierte Zustandskombinationen (inkl. `unknown`/`unavailable`) bestanden. Keine Ausführung oder HA-Konfigurationsvalidierung an der laufenden Instanz.
- **Wichtig für eine spätere HA-Umsetzung:** Bis zu einer gesonderten Live-Freigabe bleiben **beide** ursprünglichen HA-Automatisierungen aktiv. Vor Aktivierung der zusammengeführten Automation muss die alte `Bad Licht Button`-Automation separat deaktiviert/entfernt werden, um doppelte Schaltaktionen zu verhindern. Auch der Austausch von `Bad Licht`, ein Reload oder Änderungen an HA bedürfen eigener ausdrücklicher Freigaben.
- Physikalisch gleichzeitiges Schalten kann wegen Funk-/Relaisverzögerungen oder Ausfällen nicht absolut garantiert werden; Fehlzustände werden nachgeführt, sobald die betroffenen Entitäten gültige Zustände melden.


**Erfassung:** 26.10.2026 · **Quelle:** Home Assistant (lesender Einzelabruf) · **Ziel:** `fab242/HA-Automatisierung`.

- **26** Automatisierungen erfasst und als separate YAML-Dateien für den Pull Request vorgesehen.
- **21** zur Erfassung in HA aktiv; **5** in HA deaktiviert.
- Bestehende HA-IDs und Aliasse beibehalten; 5 genehmigte Dateinamens-Ausnahmen.
- **6** nutzen Blueprints; diese Abhängigkeiten sind in `README.md` dokumentiert.
- **1** vertraulicher Webhook-Wert wurde nicht exportiert, sondern durch `!secret psychotherapie_termine_webhook_id` ersetzt.
- **HA bleibt unverändert:** kein Reload, keine Aktivierung/Deaktivierung, kein Live-Import.
- **GitHub:** Änderungen zunächst ausschließlich im eigenen Arbeitsbranch/PR. Ein Merge nach `main` erfordert eine eigene Freigabe.

## Inventar und Aktivierungsstatus (Momentaufnahme)

Der Aktivierungsstatus ist **nur dokumentiert**; beim Wiedereinspielen separat prüfen. Kein dauerhafter Sync.

| HA-Alias | HA-Entity-ID | Status in HA | GitHub-Datei |
| --- | --- | --- | --- |
| Advanced Heating Control Bad | `automation.advanced_heating_control_wohn_essecke` | Deaktiviert | [`Advanced Heating Control Bad.yaml`](<automations/Advanced Heating Control Bad.yaml>) |
| Advanced Heating Control Kinderzimmer | `automation.advanced_heating_control_kinderzimmer` | Aktiv | [`Advanced Heating Control Kinderzimmer.yaml`](<automations/Advanced Heating Control Kinderzimmer.yaml>) |
| Advanced Heating Control Küche | `automation.advanced_heating_control_kuche` | Deaktiviert | [`Advanced Heating Control Küche.yaml`](<automations/Advanced Heating Control Küche.yaml>) |
| Advanced Heating Control Schlafzimmer | `automation.advanced_heating_control_bosse2` | Deaktiviert | [`Advanced Heating Control Schlafzimmer.yaml`](<automations/Advanced Heating Control Schlafzimmer.yaml>) |
| Advanced Heating Control Wohnzimmer | `automation.neue_automatisierung_kinderzimmer` | Aktiv | [`Advanced Heating Control Wohnzimmer.yaml`](<automations/Advanced Heating Control Wohnzimmer.yaml>) |
| Bad Licht | `automation.bad_licht` | Aktiv | [`Bad Licht.yaml`](<automations/Bad Licht.yaml>) |
| Bad Licht Button | `automation.bad_licht_button` | Aktiv | [`Bad Licht Button.yaml`](<automations/Bad Licht Button.yaml>) |
| Batterie unter 15% | `automation.low_battery_level_detection_notification_for_all_battery_sensors` | Aktiv | [`Batterie unter 15%.yaml`](<automations/Batterie unter 15%.yaml>) |
| Heizung – Fenstersperre | `automation.heizung_fenstersperre` | Aktiv | [`Heizung – Fenstersperre.yaml`](<automations/Heizung – Fenstersperre.yaml>) |
| Heizzeit – Kalender abgleichen | `automation.heizzeit_an` | Aktiv | [`Heizzeit – Kalender abgleichen.yaml`](<automations/Heizzeit – Kalender abgleichen.yaml>) |
| Kinderzimmer Schreibtisch Strom Ein/Aus schalten | `automation.kinderzimmer_schreibtisch_strom_ein_aus_schalten` | Aktiv | [`Kinderzimmer Schreibtisch Strom Ein-Aus schalten.yaml`](<automations/Kinderzimmer Schreibtisch Strom Ein-Aus schalten.yaml>) |
| Küche LED Unterschrank Spüle | `automation.kuche_led_unterschrank_spule` | Aktiv | [`Küche LED Unterschrank Spüle.yaml`](<automations/Küche LED Unterschrank Spüle.yaml>) |
| Morgenroutine bei Abwesenheit stoppen | `automation.morgenroutine_bei_abwesenheit_stoppen` | Aktiv | [`Morgenroutine bei Abwesenheit stoppen.yaml`](<automations/Morgenroutine bei Abwesenheit stoppen.yaml>) |
| Morgenroutine Nachrichten vorbereiten | `automation.morgenroutine_nachrichten_vorbereiten` | Aktiv | [`Morgenroutine Nachrichten vorbereiten.yaml`](<automations/Morgenroutine Nachrichten vorbereiten.yaml>) |
| Psychotherapie-Termine: Meldung vom Unraid-Browser | `automation.psychotherapie_termine_meldung_vom_unraid_browser` | Deaktiviert | [`Psychotherapie-Termine - Meldung vom Unraid-Browser.yaml`](<automations/Psychotherapie-Termine - Meldung vom Unraid-Browser.yaml>) |
| Psychotherapie-Termine: Überwachung ausgefallen | `automation.psychotherapie_termine_uberwachung_ausgefallen` | Deaktiviert | [`Psychotherapie-Termine - Überwachung ausgefallen.yaml`](<automations/Psychotherapie-Termine - Überwachung ausgefallen.yaml>) |
| Schlafzimmer Bettlicht | `automation.schlafzimmer_bettlicht_an` | Aktiv | [`Schlafzimmer Bettlicht.yaml`](<automations/Schlafzimmer Bettlicht.yaml>) |
| Tür: Halb verschlossen bereinigen | `automation.tur_halb_verschlossen_bereinigen` | Aktiv | [`Tür - Halb verschlossen bereinigen.yaml`](<automations/Tür - Halb verschlossen bereinigen.yaml>) |
| Tür: Rückkehrmodus beim Verlassen | `automation.tur_ruckkehrmodus_beim_verlassen` | Aktiv | [`Tür - Rückkehrmodus beim Verlassen.yaml`](<automations/Tür - Rückkehrmodus beim Verlassen.yaml>) |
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
