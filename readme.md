# GP2040-CE Macros Offline — Bibliothek & Editor

Eine **eigenständige Offline-Webanwendung** (`gp2040-ce-macros-offline.html`, Single-File-HTML ohne externe Abhängigkeiten) zum Verwalten, Bearbeiten, Validieren, Simulieren und Exportieren von **GP2040-CE Makros** und Combo-Paketen – optimiert für Fighting Games wie *Mortal Kombat 11 (MK11)*, *Mortal Kombat XL* und *Dragon Ball FighterZ (DBFZ)*.

Funktioniert **100 % offline** per Doppelklick, lässt sich aber optional per **USB Live-Sync** (über die lokale `gp2040-bridge.py` oder direkt per lokalem HTTP) an einen GP2040-CE-Controller anbinden und als Modul im **GP2040-CE Tools Hub** (`GP2040-MultiTool-Studio`) nutzen.

🔗 **Live-Demo (GitHub Pages):** [https://dirtybeatz.github.io/GP2040-MultiTool-Studio/gp2040-ce-macros-offline.html](https://dirtybeatz.github.io/GP2040-MultiTool-Studio/gp2040-ce-macros-offline.html)
(https://https://dirtybeatz.github.io/GP2040-MultiTool-Studio/gp2040-hub.html)
---

## Features

### 1. Combo-Bibliothek (ZIP & JSON Import)
- **Offline-ZIP-Entpacker:** Ziehe komplette `.zip`-Archive (inkl. Unterordner, Store & Deflate) oder einzelne `.json`-Dateien per Drag & Drop in den Browser.
- **Automatische Erkennung:** Ordnet importierte Dateien automatisch dem passenden Spiel (**MK11**, **DBFZ**, **Sonstige**) und Charakter zu (weitere Spiele landen sauber unter *Sonstige*).
- **Filter & Suche:** Durchsuche deine Bibliothek nach Dateinamen, Charakteren oder Makro-Labels.
- **Gezielter Import & Export:** Lade einzelne Slots direkt aus der Bibliothek oder per JSON-Import in den Editor, sichere die gesamte Bibliothek als JSON oder exportiere komplette Loadouts für GP2040-CE.

### 2. Offline Macro Editor
- **Volle GP2040-CE-Kompatibilität:** Bearbeite `macroPin`, `macroLabel`, Trigger-Modi (*Press*, *Hold Repeat*, *Toggle*), `Interruptible`, `Exclusive`, `Show Frames` und `Uses Button` – inklusive Unterstützung für erweiterte Slot-Anzahlen (z. B. 6–24 Slots bei Custom-Firmware).
- **P1/P2-Spiegelung (`⇄ P1/P2`):** Spiegelt `Left` ↔ `Right` in allen Zeilen eines Slots mit einem Klick (ideal für Seitenwechsel).
- **Flexibles Button-Layout:** Umschaltbare Anzeige zwischen **GP2040**, **PS4**, **XInput** und **Arcade**.
- **60-FPS-Präzision:** Ein-Klick-Rundung aller Eingaben auf exakte 60-FPS-Frames (`16.666 ms` / `16666 µs`).
- **Timeline-Vorschau:** Live-Simulation der Makro-Abfolge inklusive Frame-Zähler und Anzeige der aktiven Inputs.
- **Advanced Editor:** Direkter Import/Export über JSON-Arrays oder Kompakt-Notation (z. B. `2f|Down+Right+B3|1f`).

### 3. USB Live-Verbindung (Direkte Controller-Anbindung)
- **Einklappbares Live-Panel:** Zeigt Verbindungs-LED, erkanntes Board, Slot-Anzahl und aktuellen Modus an (`OFFLINE` / Bridge / direkt) – inklusive automatischer Warnung bei HTTPS/Mixed-Content.
- **Auslesen:** Lies entweder **alle Slots** oder gezielt einen **einzelnen Slot** direkt vom Controller aus.
- **Senden mit Diff-Vorschau:** Sende **alle Slots (Diff)** oder nur **ausgewählte Slots** zurück ans Board und prüfe jede Änderung vorher im Vorschau-Dialog.
- **Board-Backup & Bibliothek:** Erstelle ein direktes **Board-Backup (`.json`)** oder speichere den aktuellen Live-Stand sofort in deine Combo-Bibliothek.

### 4. Optionale Validierung (Shared Validator)
- Liegen `macro-validator.js` und/oder `gp2040-macro-api.js` im selben Ordner, werden sie automatisch eingebunden.
- Über `window.GP2040MacroValidator` prüft der Import-Dialog automatisch auf Hinweise (z. B. Struktur- oder SOCD-Konflikte). Ohne diese Dateien läuft die HTML-Datei weiterhin problemlos allein.

### 5. Dokumentation & Referenz (DE / EN)
- Integrierte zweisprachige Dokumentation (Deutsch / Englisch) mit Volltextsuche – inklusive Anleitung zur USB-Live-Funktion.
- Vollständige **Bitmask-Referenztabelle** für alle 18 GP2040-CE Gamepad-Inputs.
- Eingebauter **60-FPS-Umrechner** (Frames ↔ Millisekunden ↔ Mikrosekunden).

### 6. Selbst-Export (Portable HTML)
- Über **„Offline-HTML inkl. Bibliothek speichern (.html)“** exportierst du den gesamten aktuellen Stand (inkl. deiner importierten Combo-Bibliothek und Editor-Einstellungen) in eine einzige portable HTML-Datei.

---

## Nutzung & Deployment

### Lokal nutzen (Offline)
Einfach `gp2040-ce-macros-offline.html` (bzw. `index.html`) herunterladen und per Doppelklick in einem modernen Browser (Chrome, Edge, Firefox, Safari) öffnen – es wird kein Webserver und keine Internetverbindung benötigt.

### Lokal mit USB Live-Sync
1. Halte beim Anstecken deines Controllers **S2 (Start/Options)** gedrückt, um in den GP2040-CE-Web-Configurator-Modus (`192.168.7.1`) zu booten.
2. Starte die lokale Bridge (z. B. über `tools/Start-Hub.cmd` oder `tools/gp2040-bridge.cmd` auf `http://127.0.0.1:8787`), um CORS- und HTTPS-Sperren des Browsers zu umgehen.
3. Klicke im oberen Panel auf **Verbinden / Prüfen**. *(Zum Testen ohne Hardware kann die Bridge mit `--mock` gestartet werden.)*

### Über GitHub Pages hosten
- **Standalone (Branch-Deploy):**
  1. Stelle sicher, dass die Hauptdatei `index.html` heißt (oder eine `index.html`-Weiterleitung auf `./gp2040-ce-macros-offline.html` existiert).
  2. Gehe im Repository auf **Settings → Pages** und wähle unter **Source** die Option **Deploy from a branch** sowie Branch (`main`) und Ordner (`/(root)` oder `/docs`).
  3. Speichere die Einstellungen – nach wenigen Minuten ist die Seite online.
- **Im Tools Hub (`GitHub Actions`):**
  Wenn die Datei in `tools/` liegt, veröffentlicht der Workflow `.github/workflows/deploy-pages.yml` den Ordner automatisch auf GitHub Pages (unter **Settings → Pages → Source: GitHub Actions**).

> **Hinweis zu USB Live über HTTPS:** Auf `https://...` (GitHub Pages) blockieren Browser direkte Anfragen an `http://192.168.7.1` (Mixed Content). Starte für Live-Sync einfach parallel `gp2040-bridge.cmd` auf deinem PC – das Makro-Studio nutzt dann automatisch `http://127.0.0.1:8787`.

> **Tipp:** Wenn du vorinstallierte Combos für alle Besucher bereitstellen möchtest, importiere deine `.zip`/`.json`-Dateien lokal, klicke auf **„Offline-HTML inkl. Bibliothek speichern (.html)“**, ersetze damit die Datei im Repository (z. B. `index.html` oder `gp2040-ce-macros-offline.html`) und pushe die Änderung.

---

## Lizenz

Dieses Projekt steht zur freien privaten und Community-Nutzung zur Verfügung. GP2040-CE ist ein eigenständiges Open-Source-Firmware-Projekt.
