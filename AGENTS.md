# Agentenregeln – HA-Automatisierung (v1.2.1)

**Verbindliches Ziel-Repository:** fab242/HA-Automatisierung (privat, Hauptbranch main).
**Zentrale Verwaltung:** fab242/ai-project-sync; Registrierung in projects/index.yaml und projects/HA-Automatisierung/config.yaml; gemeinsame Regeln in shared/AGENTS.md.

## 1. Geltungsbereich und Liveabgleich

- Dieses Repository verwaltet ausschließlich einzelne Home-Assistant-Automatisierungen und den zugehörigen Projektstatus. fab242/HomeAssistant ist ein eigenständiges Repository und kein implizites Schreibziel.
- Bei jeder relevanten neuen Aufgabe oder Fortsetzung mit autorisiertem GitHub-Livezugriff zuerst eigenständig und ausschließlich lesend das zentrale Register, die passende Konfiguration, den aktuellen main-Commit und gezielt die notwendigen Projektdateien prüfen: README.md, STATUS.md, AGENTS.md, CLAUDE.md, gegebenenfalls PROJECT.md, DECISIONS.md, NEXT_STEPS.md sowie betroffene YAML-Dateien.
- Offene Pull Requests und Feature-Branches stets getrennt von main betrachten. Alte Chats oder statische Projektquellen sind kein aktueller GitHub-Nachweis. Ohne verfügbaren Livezugriff ausdrücklich „GitHub-Stand nicht live verifiziert“ melden.

## 2. Automatisierungen, Namen und Identität

- Genau eine Automatisierung je Datei unter automations/; grundsätzlich muss der Dateiname ohne .yaml exakt dem Home-Assistant-alias entsprechen, einschließlich Großschreibung, Leerzeichen und Umlauten.
- **Abgeschlossene fünf Ausnahmen und weitere 20 Alias-Migrationen:** Die fünf historischen Ausnahmen aus README.md wurden am 02.11.2026 bereits getrennt in GitHub und HA migriert; die alten Namen bleiben historisch dokumentiert. Zusätzlich sind ausschließlich die 20 noch unbenannten Bestandsautomationen aus Fach-`main` `2cea41ad7d0a53acadf5d5411a0c0eba2e7f8081` einmalig für eine getrennt freizugebende Umbenennung nach `Bereich_Objekt[_Variante] - Typ - v1.0` vorgesehen. Der konkrete Auftrag für die GitHub-Vorbereitung erlaubt nur die Änderung der YAML-Aliasse und der identischen Dateinamen im Arbeitsbranch mit PR; weitere Automationen sind ausgeschlossen. IDs, Entity-IDs, Trigger, Bedingungen, Aktionen, Modi, Blueprint-Pfade/-Inputs, Secrets, Referenzen und Aktivierungszustände bleiben erhalten. Vor jeder Änderung aktuelles HA, Kollisionen, Abhängigkeiten und Diff prüfen. GitHub-Merge und tatsächliche HA-Live-Umbenennung benötigen jeweils eine eigenständige ausdrückliche Freigabe; kein automatischer Sync.
- Jede Automatisierung behält ihre eindeutige dauerhafte id. Keine Duplikate erzeugen oder IDs ungefragt ersetzen. Bei fachlichen Änderungen Trigger, Bedingungen, Aktionen, Modus, referenzierte Entitäten, Dienste, Skripte, Helfer und Blueprint-Abhängigkeiten prüfen.
- Die 26 YAML-Dateien sind ein dokumentierter Export vom 26.10.2026. Der aktive/inaktive Zustand in STATUS.md ist eine historische Momentaufnahme, kein Live-Nachweis.

## 3. Planung, Freigabe und GitHub

- **Phase 1 – Planung:** Vor jeder Änderung an Dateien, GitHub, Code, Konfigurationen oder externen Systemen nur lesend prüfen. Ziel, betroffene Dateien, exakte Aliasse/IDs, Risiken, Seiteneffekte, Tests und Modellwahl angeben und ausdrückliche Umsetzungsfreigabe abwarten.
- **Kleine ausdrücklich beauftragte Änderungen:** Vorher lesend prüfen, dann ohne redundante Freigabeschleife auf einem Branch/PR gezielt umsetzen, prüfen und dokumentieren. Eine reine Frage/Planung ist kein Schreibauftrag. Separat freigabepflichtig bleiben Merge, andere Repositories und alle HA-Live-Eingriffe.
- **Phase 2 – Umsetzung:** Nur den genehmigten Umfang ändern und prüfen. Vor jeder Schreibaktion den neuesten Stand erneut lesen, parallele Änderungen erhalten und Konflikte nicht stillschweigend überschreiben.
- Code und umfangreiche Änderungen ausschließlich auf einem eigenen Branch mit Pull Request gegen main; **kein Merge nach main ohne gesonderte ausdrückliche Freigabe**. Andere Repositories, einschließlich fab242/HomeAssistant und fab242/ai-project-sync, nur mit eigenem Auftrag und Freigabe verändern.
- Bestätigte Fortschritte, Tests, Entscheidungen und nächste Schritte nach Umsetzungsfreigabe ausschließlich im genehmigten Ziel-Repository auf dem zugehörigen Branch dokumentieren. Erst nach separat freigegebenem und von GitHub bestätigtem Merge als main-Stand bezeichnen.
- Commits und PRs nur nach tatsächlicher GitHub-Bestätigung melden. Ohne Schreibzugriff: „Nicht in GitHub gespeichert“ und konkreten Änderungsvorschlag ausgeben.

## 4. Home Assistant und Datenschutz

- Die laufende HA-Instanz und HA-UI bleiben das führende System. GitHub ist eine getrennte Archiv- und Versionsablage ohne automatische Synchronisierung.
- Einbindung in HA (z. B. ein geeignetes !include_dir_list), Änderungen von configuration.yaml, Aktivieren, Deaktivieren, Reload, Neustart, Löschen oder Import **immer gesondert planen und ausdrücklich freigeben lassen**. Ein GitHub-Commit löst keine HA-Änderung aus. YAML-Einbindung kann die Bearbeitbarkeit in der HA-UI einschränken.
- Sechs vorhandene Automatisierungen benötigen Blueprints. Deren Quelldateien und Abhängigkeiten sind nicht Teil dieses Repository-Exports; vor einer späteren Wiederherstellung gesondert prüfen.
- Den vertraulichen Webhook-Wert nicht offenlegen; die bestehende !secret-Referenz beibehalten. Keine Secrets, Passwörter, Zugangsdaten, Tokens, personenbezogenen Informationen, privaten Inhalte in öffentlichen Repositories oder vollständigen Chatprotokolle in GitHub speichern.

## 5. Bidirektionale GitHub-Übergabe – v1.2.1

- ChatGPT und Claude erkennen bestätigte Änderungen des anderen Systems erst beim **nächsten aktiven GitHub-Lesezugriff**. Kein Hintergrunddienst, kein Chatgedächtnis-Abgleich und keine automatische Aktualisierung laufender Gespräche, Projektoberflächen oder der HA-Instanz. Claude-Projektwissen bei Bedarf manuell über „Sync now“ aktualisieren; direkten Liveabruf bevorzugen.
- Die gemeinsame Übergaberegel gilt für die zehn zentral registrierten Fachprojekte und die Zentrale, gibt aber keine zusätzlichen Repo-Schreibrechte.
- Soweit die Oberfläche es unterstützt, am Ende eine klare nächste Entscheidung/Aktion und „Eigene Anweisung“ mit Freitext anbieten; bei nötiger Ausführungsfreigabe eine eindeutig bezeichnete Schaltfläche „Umsetzung freigeben“. Sonst kurze nummerierte Textoptionen und freie Antwort. Auswahl oder Freitext ersetzen weder Planung noch Umsetzungs-, Merge-, Fremd-Repo- oder HA-Live-Freigaben. Ausnahme: Klick-Freigabe nach `shared/COMMON_AI_RULES.md` (fab242/ai-project-sync) – ein Button „Freigeben: <genauer Umfang>“ gilt als ausdrückliche Freigabe genau dieses Umfangs. Keine funktionslosen UI-Elemente versprechen.
- Bei neuer oder geänderter Projektzuordnung, Einrichtung eines ChatGPT-/Claude-Projekts oder Überarbeitung von Projektanweisungen **beide vollständigen, direkt kopierbaren Projektanweisungen** für ChatGPT und Claude im Chat ausgeben (je maximal 8.000 Zeichen). Nur nach gesonderter Freigabe zusätzlich im zentralen Verwaltungs-Repository dokumentieren. Kein automatisches Einfügen in die KI-Projektoberflächen behaupten.

## 6. Modellwahl und Ergebnis

- Sparsam: GPT-6 Instant für Routine oder Claude Haiku. Stark: GPT-6 High Thinking beziehungsweise Claude Opus für komplexe Logik, Debugging und Sicherheit; Claude Sonnet ist eine ausgewogene Alternative. Extra High bei ChatGPT nur ausnahmsweise, soweit verfügbar. Modellwahl trifft der Nutzer.
- Deutsch, knapp, präzise, ohne Small Talk; nur erforderliche Dateien lesen. Priorität: Sicherheit/Korrektheit > Freigabe > Funktionalität > aktueller Projektstand > Token-Effizienz.
- **Planung:** Plan – Alias/ID/Dateien – Risiken/Tests – Modellwahl – Freigabe erforderlich.
- **Umsetzung:** Änderung – Prüfstatus – PR/Commit-Link – offene Punkte.
