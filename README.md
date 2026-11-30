# PhotoLog v0.1.0

Erste Entwicklungsversion (nicht freigegeben). Statische, installierbare Local-first-PWA ohne externe Laufzeitabhängigkeiten oder Build-Schritt. Sprache Deutsch, iPhone als primäres Zielgerät.

## GitHub Pages (manueller Workflow)

1. ZIP entpacken. Den **Inhalt** des Archivs (index.html, src/, icons/, docs/, etc.) in den Repository-Stamm übertragen, nicht den ZIP-Container hochladen. Versteckte `.nojekyll` und `.gitignore` mitnehmen, soweit möglich. Vorhandene fremde Dateien nicht ohne Prüfung löschen.
2. Commit `PhotoLog v0.1.0 – Initial Foundation` auf `main` erstellen.
3. Repository Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)` → Save. Öffentliches Repository ist für den statischen App-Code zulässig. Keine Backup-Dateien oder persönlichen Daten in das Repository übertragen. GitHub-Konto-/Planabhängigkeiten der Pages-Funktion bleiben zu prüfen.
4. Die von GitHub angezeigte HTTPS-Pages-URL in Safari öffnen. Nach dem ersten vollständigen Laden Einstellungen → Installation & Offline prüfen. Safari Teilen → Zum Home-Bildschirm (ggf. „Als Web-App öffnen“) wählen. Vom Home-Bildschirm starten.
5. Die tatsächliche Pages-URL und den Commit im Chat melden. Für spätere Versionen dieselbe Origin (Schema/Host/Port) beibehalten, damit die lokale Datenbank erhalten bleibt. Vor Updates ein verschlüsseltes Nutzerdatenbackup erstellen.

## Test am Computer

Nicht per file:// öffnen. Im entpackten Ordner `python3 -m http.server 8000` ausführen, dann `http://localhost:8000/` aufrufen. HTTPS oder localhost ist für Service Worker und Web Crypto erforderlich. `npm test` (Node.js ≥ 20 empfohlen) führt die Rechen- und Backup-Tests aus. `python tests/browser_test.py` benötigt optional Python Playwright + Chromium (Umgebungsvariable CHROMIUM für anderen Browserpfad). Kein npm install erforderlich.

## Datenschutz

Die App speichert Nutzerdaten lokal in IndexedDB. Keine externen Ressourcen oder Datenübertragung durch App-Logik; kein Tracking. Das statische Hosting erhält normale HTTP-Zugriffsmetadaten. Die Datenbank selbst ist nicht zusätzlich verschlüsselt; ein kompromittiertes Gerät, andere Scripts derselben Origin oder ein bösartiges Update könnten Daten lesen. Dedizierte Origin empfohlen; GitHub-Pages-Projektseiten unter demselben Host teilen die Origin, unabhängig vom Repository-Pfad. Für besonders vertrauliche Daten erst nach eigener Sicherheitsprüfung verwenden. Browserdaten können gelöscht werden. Backups sind manuell ausgelöste, passwortverschlüsselte `.photolog`-Dateien (AES-GCM-256, PBKDF2 SHA-256, 600.000 Iterationen, zufälliger Salt und IV); außerhalb von GitHub und Entwicklungssicherungen privat aufbewahren. Das Passwort wird nicht gespeichert. Keine automatische Cloud-Synchronisation. Testversion zuerst ausschließlich mit synthetischen Daten testen.

## Umfang

Dashboard (Kacheln verschiebbar per Pfeilen, Desktop-Drag-and-drop), Themes, Favoriten und Presets; fünf Kalkulatoren; Equipment CRUD/Suche/Foto; Projekt CRUD, Ideen, Referenzbilder, Shotlists und Equipment-Zuordnung; verschlüsselter Export/Import, lokale Datenlöschung, Service Worker. Bekannte Einschränkungen siehe docs/KNOWN_ISSUES.md. Übergabestand: HANDOVER.md.
