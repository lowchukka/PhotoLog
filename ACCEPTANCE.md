# Abnahme v0.1.0
Stand: 30.11.2026. Nutzerabnahme nicht erfolgt.

## Tatsächliche technische Tests
- BESTANDEN: `node --check src/app.js`, `node --check src/db.js`, `node --check sw.js`.
- BESTANDEN: `npm test`, 7/7 Testgruppen: Shutter 25/180=1/50 und 50/180=1/100, 360°/ungültig; ND 3 Stops=8, Randfälle; EV100 und inverse Auflösung; Framerate 60→24=40 %, Speicher 100 Mbit/s×60 min=45 GB; Dezimal-/Bruchparser; Schema/Referenzen; verschlüsselter Backup-Roundtrip, falsches Passwort/Manipulation.
- NICHT GETESTET: Browser-Integration via Playwright/Chromium: Navigation mit `net::ERR_BLOCKED_BY_ADMINISTRATOR` abgebrochen. Kein Browser-Funktionstest ausgeführt. Browser-Skript für spätere Ausführung enthalten.
- NICHT GETESTET: iOS Safari/Home-Screen, echte Offline-Reloads, Touch, UI, Datenpersistenz im Browser, Deployment und Netzwerkanalyse.

## Praktische Abnahme (alle offen, mit synthetischen Testdaten)
- [ ] Pages-URL laden; Home-Screen-Installation, Icon/Splash und Navigation.
- [ ] Hell/Dunkel/System, Kacheln umordnen; Reihenfolge nach Neustart erhalten.
- [ ] Equipment erstellen/suchen/bearbeiten/Foto/löschen.
- [ ] Alle fünf Rechner, Referenzwerte/Randfälle, Presets/Favoriten.
- [ ] Projekt erstellen/bearbeiten, Idee, Referenzfoto, Shot und Equipment zuordnen.
- [ ] Shot abhaken, Daten nach Neustart wieder vorhanden; Equipment-Löschung entfernt Zuordnung.
- [ ] Offline-Cache bereit: Flugmodus, App neu starten, Rechner und Projekte nutzen.
- [ ] Verschlüsseltes Backup exportieren; falsches Passwort ablehnen; Datenlöschung erst mit Testdaten/Backup; Import wiederherstellen.
- [ ] Keine persönliche Datenübertragung; keine persönlichen Daten ins Repository; UI ohne Überlauf.
- [ ] Rückmeldung und ausdrückliche Versionsfreigabe separat dokumentieren.

- BESTANDEN: Syntax aller JS-Module; Manifest-Icon-Abmessungen und Existenz aller Cache-Dateien statisch geprüft.
