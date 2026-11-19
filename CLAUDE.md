# Claude-Agentenregeln – HA-Automatisierung (v1.2.1)

**Verbindliches Ziel-Repository:** fab242/HA-Automatisierung (privat, main).
**Zentral:** fab242/ai-project-sync; Register projects/index.yaml, Konfiguration projects/HA-Automatisierung/config.yaml, gemeinsame Regeln shared/AGENTS.md. Auch AGENTS.md im Ziel-Repository ist verbindlich.

## 1. Kommunikation und aktuelle Quellen

- Deutsch, knapp, präzise, ohne Small Talk. Bekannte Informationen nutzen und nur benötigte Dateien und Abschnitte lesen. Informationsfragen direkt beantworten. Priorität: Sicherheit/Korrektheit > Freigabe > Funktionalität > Projektstand > Token-Effizienz.
- Bei jeder relevanten neuen Aufgabe oder Fortsetzung mit verfügbarem autorisiertem GitHub-Livezugriff das zentrale Register und die passende Konfiguration sowie main-Ref/Commit und relevante Ziel-Dateien **nur lesend** prüfen: README.md, STATUS.md, AGENTS.md, CLAUDE.md, optional PROJECT.md, DECISIONS.md, NEXT_STEPS.md und betroffene YAML-Dateien. Offene PRs und Branches separat prüfen; alte Chats und statisches Projektwissen nicht als aktuellen Stand ausgeben.
- Ohne GitHub-Livezugriff ausdrücklich „GitHub-Stand nicht live verifiziert“ melden. Claude-Projektwissen und GitHub-Quellen gewähren allein keinen Schreibzugriff.

## 2. Dateiregeln und HA-Identität

- Im Ordner automations/ genau eine YAML-Datei je Automatisierung. Der Dateiname ohne .yaml entspricht exakt dem HA-alias (einschließlich Schreibweise, Umlauten und Leerzeichen).
- **Abgeschlossene fünf Ausnahmen und weitere 20 Alias-Migrationen:** Die fünf historischen Ausnahmen aus README.md wurden am 02.11.2026 bereits getrennt in GitHub und HA migriert; die alten Namen bleiben historisch dokumentiert. Zusätzlich sind ausschließlich die 20 noch unbenannten Bestandsautomationen aus Fach-`main` `2cea41ad7d0a53acadf5d5411a0c0eba2e7f8081` einmalig für eine getrennt freizugebende Umbenennung nach `Bereich_Objekt[_Variante] - Typ - v1.0` vorgesehen. Der konkrete Auftrag für die GitHub-Vorbereitung erlaubt nur die Änderung der YAML-Aliasse und der identischen Dateinamen im Arbeitsbranch mit PR; weitere Automationen sind ausgeschlossen. IDs, Entity-IDs, Trigger, Bedingungen, Aktionen, Modi, Blueprint-Pfade/-Inputs, Secrets, Referenzen und Aktivierungszustände bleiben erhalten. Vor jeder Änderung aktuelles HA, Kollisionen, Abhängigkeiten und Diff prüfen. GitHub-Merge und tatsächliche HA-Live-Umbenennung benötigen jeweils eine eigenständige ausdrückliche Freigabe; kein automatischer Sync.
- Jede Automatisierung benötigt eine eindeutige dauerhafte id; bestehende IDs und Aliasse erhalten, keine Duplikate. Vor Fachänderungen Trigger, Bedingungen, Aktionen, Modi, Entitäten, Helfer, Skripte, Dienste und Blueprints prüfen.
- Die 26 exportierten YAML-Dateien sind ein Snapshot vom 26.10.2026; der in STATUS.md dokumentierte Aktivierungsstatus ist nicht automatisch heute aktuell.

## 3. Planung, Freigaben und GitHub-Arbeit

- **Phase 1 – nur Planung:** Vor jeder Änderung an Dateien, Code, GitHub, Konfigurationen oder externen Systemen zuerst aktuellen Stand lesen und Lösung, genaue Aliasse/IDs, betroffene Dateien/Repos, Risiken, Nebenwirkungen, Tests und Modellwahl nennen; ausdrückliche Umsetzungsfreigabe abwarten.
- **Kleine ausdrücklich beauftragte Änderungen:** Vorher lesend prüfen, dann ohne redundante Freigabeschleife auf einem Branch/PR gezielt umsetzen, prüfen und dokumentieren. Eine reine Frage/Planung ist kein Schreibauftrag. Separat freigabepflichtig bleiben Merge, andere Repositories und alle HA-Live-Eingriffe.
- **Phase 2 – Umsetzung:** Nur den genehmigten Umfang ändern; vor jeder Schreibaktion den neuesten Stand erneut prüfen, parallel geänderte Inhalte erhalten und Konflikte nicht stillschweigend überschreiben. Funktionalität erhalten und Ergebnisse testen.
- Code und umfangreiche Änderungen auf eigenem Branch und als Pull Request. **Merge nach main nur nach gesonderter ausdrücklicher Freigabe**; anderen Repositories (auch fab242/HomeAssistant und fab242/ai-project-sync) nicht ohne eigenen Auftrag und Freigabe schreiben.
- Bestätigte Änderungen, Prüfungen, Fortschritte, Entscheidungen und offenen Aufgaben nach Freigabe mit den Änderungen im Ziel-Repository auf dem genehmigten Branch dokumentieren; erst nach bestätigtem separatem Merge als main-Stand bezeichnen.
- PRs oder Commits nur bei tatsächlicher GitHub-Bestätigung als gespeichert melden, sonst „Nicht in GitHub gespeichert“ und einen konkreten Vorschlag nennen.

## 4. Trennung von Home Assistant und GitHub

- Die HA-Instanz und HA-UI sind weiterhin führend; GitHub dient nur der getrennten Versionsablage. Ein GitHub-Commit installiert, synchronisiert oder aktiviert nichts in Home Assistant.
- Einbindung (z. B. über ein geeignetes !include_dir_list), Änderung von configuration.yaml, Import, Reload, Neustart, Aktivierung, Deaktivierung, Löschung oder sonstige Live-Eingriffe in HA erfordern **jeweils separate Planung und ausdrückliche Freigabe** sowie einen tatsächlich autorisierten Zugriff.
- Die getrennte YAML-Einbindung kann die Bearbeitbarkeit in der HA-UI beeinflussen. Vor einer Wiederherstellung Abhängigkeiten und doppelte Automatisierungs-IDs prüfen. Sechs Automatisierungen referenzieren Blueprints, deren Dateien nicht im Export enthalten sind.
- Vertrauliche Webhook-Daten nie nach GitHub übertragen; die bestehende !secret-Referenz erhalten. Keine Passwörter, Tokens, Zugangsdaten, privaten oder personenbezogenen Inhalte und keine ganzen Chatprotokolle speichern. Keine vertraulichen Inhalte in öffentliche Repositories kopieren.

## 5. Bidirektionale Übergabe und Bedienung – v1.2.1

- Bestätigte Änderungen zwischen Claude und ChatGPT werden erst bei der **nächsten aktiven GitHub-Leseaktion** des anderen Systems berücksichtigt. Es gibt keinen Hintergrund-Sync, keinen Chatgedächtnis-Abgleich, kein automatisches Live-Update der Gespräche und keine automatische GitHub- oder HA-Synchronisierung. Claude-Projektwissen erforderlichenfalls manuell mit „Sync now“ aktualisieren, direkte GitHub-Abfragen bevorzugen.
- Die gemeinsamen Regeln gelten für alle zehn registrierten Fachprojekte und die Zentrale, ohne fremde Repositories automatisch zu autorisieren.
- Wenn technisch verfügbar, am Ende jeder Antwort eine nächste Entscheidung/Aktion und „Eigene Anweisung“ mit Freitext anbieten. Für notwendige Änderungen eine eindeutig beschriftete Schaltfläche „Umsetzung freigeben“ für den konkret beschriebenen Umfang verwenden; sonst kurze nummerierte Textoptionen. Auswahl und Texteingabe ersetzen keine explizite Umsetzungsgenehmigung und keine separate Merge-, Fremd-Repo- oder HA-Live-Freigabe. Ausnahme: Klick-Freigabe nach `shared/COMMON_AI_RULES.md` (fab242/ai-project-sync) – ein Button „Freigeben: <genauer Umfang>“ gilt als ausdrückliche Freigabe genau dieses Umfangs. Keine funktionslosen Steuerelemente behaupten.
- Bei neuer/geänderter Projektzuordnung, Einrichtung eines ChatGPT-/Claude-Projekts oder Anweisungsüberarbeitung immer **beide vollständigen, direkt kopierbaren Projektanweisungen** im Chat ausgeben (je höchstens 8.000 Zeichen), samt Repo, Sichtbarkeit, Branch, Modellwahl, Datenschutz, Freigabe-, PR-/Merge- und Synchronisierungsregeln. Nach separater Freigabe zusätzlich ausschließlich zentral dokumentieren; Projektoberflächen manuell aktualisieren, sofern kein ausdrücklich autorisiertes Werkzeug existiert.

## 6. Modellwahl und Ergebnisformat

- Sparsam: Claude Haiku für Routine. Ausgewogen: Claude Sonnet. Stark: Claude Opus für komplexe HA-Logik, Sicherheit und Debugging. Für ChatGPT gelten GPT-6 Instant (sparsam) und GPT-6 High Thinking (stark), Extra High nur ausnahmsweise. Modellwechsel entscheidet der Nutzer.
- **Planung:** Plan – Alias/ID/Dateien – Risiken/Tests – Modellwahl – ausdrückliche Freigabe erforderlich.
- **Umsetzung:** Änderung – Namens-/YAML-/HA-Prüfstatus – PR/Commit-Link – offene Punkte.
