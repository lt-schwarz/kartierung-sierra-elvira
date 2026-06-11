# 🗺️ QGIS-Bodenkartierung – Sierra Elvira

> **Edafologie-Projekt** | Granada, Spanien  
> Kartierung von Bodenprofilen in der Sierra Elvira mithilfe von QGIS 3.x und Python-Automatisierung.

---

## 📌 Projektbeschreibung

Im Rahmen eines edafologischen Geländepraktikums wurden **vier Bodenprofile (P1–P4)** im Gebiet der Sierra Elvira (Granada) aufgenommen und kartographisch ausgewertet. Die Sierra Elvira ist ein isolierter, durch geologische Hebung entstandener Kalksteinrücken nordwestlich von Granada.

Ziel war es, die Lage der Profile präzise zu verorten und die Ergebnisse in professionellen, druckfertigen Karten darzustellen.

---

## 🗺️ Erstellte Karten

### 1. Situationskarte – Lage und Übersicht

![Situationskarte Sierra Elvira](karten/01_Mapa_Situacion.png)

> Zeigt die geographische Lage der Sierra Elvira im Kontext der Provinz Granada. Die vier Bodenprofil-Standorte (P1–P4) sind als rote Markierungspunkte eingetragen.

---

### 2. Orthofoto – Luftbildauswertung

![Orthofoto Karte Sierra Elvira](karten/02_Mapa_Ortofoto.png)

> Hochauflösendes Orthofoto (PNOA, IGN Spanien) mit eingezeichneten Profilpunkten. Ermöglicht die visuelle Verortung der Untersuchungsgebiete im Gelände.

---

### 3. Landnutzungskarte (SIOSE)

![Landnutzungskarte Sierra Elvira](karten/03_Mapa_Usos_Suelo.png)

> Basierend auf dem offiziellen spanischen SIOSE-Datensatz. Zeigt die Landnutzungsklassen im Einzugsgebiet: Matorral, Olivenhaine, Ackerland und natürliche Vegetation.

---

### 📷 Referenzfoto – Geologische Karte (Feldarbeit)

![Geologische Referenzkarte](karten/IMG_2427.JPG)

> Foto der originalen MTN50-Geologischen Karte (Hoja 1009, Granada), aufgenommen im Gelände. Diente als Grundlage für die digitale Kartierung in QGIS.

---

## 🐍 Python-Automatisierung

Das Skript [`skripte/qgis_kartierungs_automat.py`](skripte/qgis_kartierungs_automat.py) automatisiert den gesamten QGIS-Workflow:

| Funktion | Beschreibung |
|---|---|
| `add_wms_map()` | Lädt die offizielle MTN50-Karte via WMS (IGN Spanien) |
| `load_points()` | Liest Bodenprofil-Koordinaten aus `daten/sitio.csv` und stilisiert sie (rote Punkte, Beschriftung P1–P4) |
| `create_situacion_layout()` | Erzeugt das Drucklayout der Situationskarte (A4 Querformat) |

### Nutzung in QGIS

1. QGIS 3.x öffnen und das Skript in der Python-Konsole laden.
2. Die Datei `daten/sitio.csv` mit den eigenen Koordinaten befüllen.
3. Skript ausführen – alle Layer und Layouts werden automatisch erzeugt.

---

## 📁 Projektstruktur

```
kartierung-sierra-elvira/
├── README.md                          # Diese Datei
├── daten/
│   └── sitio.csv                      # Bodenprofil-Koordinaten (lat/lon)
├── vorlagen/
│   └── karte 1 topo.qpt               # QGIS-Layout-Vorlage (A4)
├── skripte/
│   └── qgis_kartierungs_automat.py    # Vollautomatisches Kartierungs-Skript
└── karten/
    ├── 01_Mapa_Situacion.png          # Situationskarte
    ├── 02_Mapa_Ortofoto.png           # Orthofoto-Karte (PNOA)
    ├── 03_Mapa_Usos_Suelo.png        # Landnutzungskarte (SIOSE)
    └── IMG_2427.JPG                   # Referenzfoto Feldarbeit
```

---

## 🛠️ Verwendete Software & Datenquellen

- **QGIS 3.x** – Open-Source GIS
- **Python / PyQGIS** – Automatisierung der Kartenerstellung
- **IGN España WMS** – Offizielle Kartengrundlagen (MTN50, PNOA-Ortofoto)
- **SIOSE** – Sistema de Información sobre Ocupación del Suelo de España

---

*Projekt erstellt im Rahmen des Edafologie-Studiums | Universität Granada*
