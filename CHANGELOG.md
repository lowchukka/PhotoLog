# Changelog
## v0.1.1 – 30.11.2026 – Flat deployment / Startfehler
- Nutzer meldet unformatierten Splashscreen in GitHub Pages; Startabnahme v0.1.0 fehlgeschlagen. Ursache wahrscheinlich fehlende oder falsch platzierte Ressourcen; tatsächlicher Repository-Bestand nicht verifiziert.
- Alle 24 Dateien flach, keine versteckten Pflichtdateien, Pfade in HTML, Manifest, Cache, Testskripten und Dokumenten angepasst.
- Cache-Version aktualisiert; Installation lädt Ressourcen mit cache: reload; Splash zeigt Ladehinweis.
- Datenbankname, Schema, Backupformat, Design und bisherige Funktionen unverändert.
- 7/7 Unit-Tests, Syntax- und Pfadprüfung bestanden. Browsernavigation weiterhin blockiert; erneute iPhone-Abnahme ausstehend.

## v0.1.0 – 30.11.2026 – Entwicklungsversion
- Erstes statisches PWA-Grundgerüst: Dashboard, Theme, lokale Icons, Splashscreen, Navigation, Offline-Cache.
- Equipment Manager mit CRUD, Kategorie/Suche, lokalen Bildern und drei spezifischen Freitextfeldern.
- Calculator Suite: Belichtung/EV100, ND, Shutter Angle, Framerate, Speicher, Favoriten und Presets.
- Project & Idea Manager: Projekte, Ideen, Moodboard, Shotlist, Equipment-Zuordnung.
- IndexedDB, verschlüsselter Backup-Export/Import, explizite lokale Datenlöschung, CSP und keine externen Ressourcen.
- 7 Unit-Testgruppen bestanden; UI-/Offline-Integration durch Browserumgebung blockiert; iPhone-Abnahme ausstehend.
- Neue konsistente Projektdokumentation, historische Merkdatei v0.2 im ursprünglichen Drive-Archiv erhalten.
