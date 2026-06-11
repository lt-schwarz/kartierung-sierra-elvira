# Projekt: QGIS‑Bodenkartierung Sierra Elvira

## Überblick
Dieses Repository enthält ein **einzelnes, automatisiertes Python‑Skript** für QGIS, das:

1. **WMS‑Karten** (z. B. das offizielle MTN50‑Raster) lädt.
2. **Bodenprofil‑Punkte** aus einer CSV (`daten/sitio.csv`) einliest und stilistisch (roter Kreis, Weiß‑Halo, Beschriftung P1‑P4) darstellt.
3. **Vier Layout‑Export‑Templates** erzeugt (Situationskarte, Geologische Karte, Nutzungskarte, Orthofoto).
4. **Exportiert** die fertigen Karten als PNG in `karten/`.

Alle Pfade sind **relativ** zum Projekt‑Stamm, sodass das Skript auf jedem Rechner funktioniert, auf dem QGIS 3.x installiert ist.

## Installation & Nutzung
1. **QGIS‑Python‑Umgebung** aktivieren (QGIS 3.x, PyQt5).
2. Repository klonen und ins Verzeichnis wechseln.
3. `pip install -r requirements.txt` (falls weitere Pakete nötig sind).
4. Das Skript ausführen:
   ```bash
   python skripte/qgis_kartierungs_automat.py
   ```
   Das Skript öffnet die Layout‑Designer‑Fenster und erstellt die Karten.

## Verzeichnisstruktur
```
qgis-bodenkartierung-sierra-elvira/
├── README.md                         # Diese Datei
├── .gitignore                        # Ignoriert OS‑ und Python‑Artefakte
├── daten/
│   └── sitio.csv                     # Beispiel‑CSV mit Profil‑Koordinaten
├── vorlagen/
│   └── karte_1_topo.qpt               # QGIS‑Layout‑Template
├── skripte/
│   └── qgis_kartierungs_automat.py    # Alle Automatisierungsschritte
├── karten/                             # Exportierte PNG‑Karten
└── .github/                           # (Optional) CI‑Konfiguration
```

## Screenshots (Beispiele)
![Situationskarte](karten/01_Mapa_Situacion.png)
![Geologische Karte](karten/02_Mapa_Geologico_Final.png)
![Nutzungs‑Karte](karten/03_Mapa_Usos_Suelo.png)
![Orthofoto](karten/04_Mapa_Ortofoto.png)

---
*Dieses Repository wurde gebaut, um Ihre Bewerbung mit einer professionell präsentierten QGIS‑Analyse zu stärken.*
