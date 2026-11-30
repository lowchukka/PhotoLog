# Bekannte Einschränkungen / offene Prüfungen
- Browser-Integrationstest wurde durch `net::ERR_BLOCKED_BY_ADMINISTRATOR` bei Navigation zum lokalen Testserver blockiert. Keine tatsächliche UI-, Browser-, Offline- oder Netzwerkanalyse bestanden behaupten. iPhone-/Safari-Test offen. Testskript enthalten.
- Nicht zusätzlich auf App-Ebene verschlüsselte IndexedDB; Browser-/OS-Datenlöschung, Speichergrenzen, andere Apps derselben Origin und kompromittiertes Hosting/Update sind Risiken. Kein App-Lock. Testversion zunächst ausschließlich mit Testdaten nutzen.
- GitHub-/Pages-Status nicht verifiziert. Kein direktes Deployment durchgeführt.
- Bilder werden komprimiert, kein Original- oder HEIC-Support garantiert (abhängig vom Browserdecoder). Backup-Import max. 100 MB. Keine Quota-Verwaltung; Speichern kann bei Speicherknappheit scheitern.
- State wird vollständig geschrieben; kein gleichzeitiges Bearbeiten in mehreren Fenstern empfohlen. Keine Migration eines älteren App-Stands vorhanden; Erstversion.
- Touch-Kachelreihenfolge per Pfeiltasten, Drag-and-drop nur Desktop vorgesehen.
- Equipment-Felder noch Freitext; keine Kompatibilitätsprüfung oder automatische Werteübernahme. Locations, Drehtage, Storyboards, Takes, Sets, Packlisten und historische Setup-Snapshots später.
- Service-Worker-Update, tatsächliche Offline-Funktion und Cache-/Origin-Verhalten auf iOS praktisch prüfen.
