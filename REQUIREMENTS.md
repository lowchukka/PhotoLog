# Anforderungen
## Bestätigt
- Drei zentrale, vernetzte Module; iPhone-optimierte Oberfläche; TimeLog nur unverbindliche Vorlage.
- GitHub manuell mit vollständigen ZIP-Versionen, Drive-Sicherung jeder bereitgestellten Version, Dokumentation und Übergabe.
- Öffentlicher Code zulässig; private Nutzerdaten, kein automatischer externer Datentransfer; getrennte Backups.
- v0.1.0-Entwicklungsumfang (freigegeben als Entwicklung, nicht abgenommen): Dashboard, Kachelanordnung, Splash/Icon, System-/Hell-/Dunkelmodus, Navigation; Equipment-Verwaltung und Fotos; Belichtung/EV100, ND, Shutter Angle, Framerate und Speicher; Projekte, Ideen, Moodboards, Shotlists, Equipment-Zuordnung; lokale Persistenz, PWA/Offline, manueller Backup-Export/Import.
- Ab v0.1.1 flache ZIP-Struktur ohne Unterordner, alle Ressourcenpfade passend zur Wurzelebene, keine versteckten Pflichtdateien.
## Umsetzung und Präzisierungen
- Geräteprofile zunächst drei kategoriespezifische Freitextfelder statt umfassender strukturierter technischer Datenbank.
- Fotos/Referenzen lokal als komprimierte JPEGs (max. 1200 px, Eingabedatei max. 20 MB), keine Originalbibliothek. Moodboard als Raster.
- Kacheln mit Pfeilen auf Touch und Desktop verschiebbar; Desktop Drag-and-drop zusätzlich, kein Touch-Drag in v0.1.0.
- Fünf Rechner mit frei wählbaren Werten, Referenzwerten, Einheiten, Favoriten/Presets. EV100 als ISO-normalisierter Belichtungswert, keine gesonderte EV-Kompensationsoberfläche.
- Sicherung als passwortverschlüsseltes Backup; Import ersetzt vorhandene Daten nur nach expliziter Bestätigung.
## Später / nicht bestätigt im Detail
Kompatibilität und Sets, strukturierte Sensor-/Codecprofile, optische Rechner, Storyboards, Locations, Drehtage, Takes, erweiterte Planung, App-Sperre, Synchronisation (nur nach Freigabe). Roadmap ist Entwurf.
