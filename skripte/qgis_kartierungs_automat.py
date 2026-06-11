import csv
import os
from qgis.core import (
    QgsProject, QgsRasterLayer, QgsVectorLayer, QgsFeature, QgsGeometry, QgsPointXY,
    QgsMarkerSymbol, QgsSingleSymbolRenderer, QgsPalLayerSettings,
    QgsTextFormat, QgsTextBufferSettings, QgsVectorLayerSimpleLabeling
)
from qgis.utils import iface
from PyQt5.QtGui import QColor, QFont

# ---------------------------------------------------------------------------
# Hilfsfunktionen
# ---------------------------------------------------------------------------

def add_wms_map():
    """Lädt die offizielle MTN50‑Karte (oder eine Alternative)."""
    uri = "crs=EPSG:3857&format=image/png&layers=mtn50&styles=default&url=http://www.ign.es/wms-inspire/mapa-raster"
    layer = QgsRasterLayer(uri, "Original_Karte_Prof_Style", "wms")
    if layer.isValid():
        QgsProject.instance().addMapLayer(layer)
        print('>>> SUCCESS: Die Prof‑Karte wurde geladen.')
    else:
        print('>>> FAILED: MTN50 nicht verfügbar – versuche Base‑Karte.')
        uri2 = "crs=EPSG:3857&format=image/png&layers=mapa-raster&styles=default&url=http://www.ign.es/wms-inspire/ign-base"
        layer2 = QgsRasterLayer(uri2, "IGN_Base_Mapa", "wms")
        if layer2.isValid():
            QgsProject.instance().addMapLayer(layer2)
            print('>>> SUCCESS: Alternative Base‑Karte geladen.')
        else:
            print('>>> FAILED: Keine WMS‑Karte gefunden.')


def load_points(csv_path="daten/sitio.csv"):
    """Liest Bodenprofil‑Punkte aus einer CSV und fügt sie als Layer hinzu.
    Erwartete Spalten: perfil_id, lat_dec, lon_dec
    """
    layer_name = "Bodenprofile_EDA_Dynamic"
    # Entferne evtl. vorhandenen Layer
    for l in QgsProject.instance().mapLayersByName(layer_name):
        QgsProject.instance().removeMapLayer(l.id())
    # CSV einlesen
    points = []
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader):
            label = f"P{i+1}"
            points.append((row['perfil_id'], label, float(row['lat_dec']), float(row['lon_dec'])))
    # Layer erzeugen
    uri = "Point?crs=epsg:4326&field=id:string&field=label:string&index=yes"
    layer = QgsVectorLayer(uri, layer_name, "memory")
    prov = layer.dataProvider()
    for pid, lbl, lat, lon in points:
        f = QgsFeature()
        f.setGeometry(QgsGeometry.fromPointXY(QgsPointXY(lon, lat)))
        f.setAttributes([pid, lbl])
        prov.addFeatures([f])
    # Symbolik (roter Kreis)
    symbol = QgsMarkerSymbol.createSimple({'name': 'circle', 'color': 'red', 'outline_color': 'black', 'size': '4'})
    layer.setRenderer(QgsSingleSymbolRenderer(symbol))
    # Beschriftung
    settings = QgsPalLayerSettings()
    settings.fieldName = "label"
    settings.enabled = True
    fmt = QgsTextFormat()
    fmt.setSize(12)
    fmt.setNamedStyle("Bold")
    fmt.setColor(QColor('red'))
    buf = QgsTextBufferSettings()
    buf.setEnabled(True)
    buf.setSize(1)
    buf.setColor(QColor('white'))
    fmt.setBuffer(buf)
    settings.setFormat(fmt)
    settings.placement = QgsPalLayerSettings.AroundPoint
    settings.dist = 2
    layer.setLabeling(QgsVectorLayerSimpleLabeling(settings))
    layer.setLabelsEnabled(True)
    QgsProject.instance().addMapLayer(layer)
    print('>>> Punkte‑Layer hinzugefügt und gestylt.')

# ---------------------------------------------------------------------------
# Layout‑Funktionen (einfaches Beispiel für Situationskarte)
# ---------------------------------------------------------------------------

def create_situacion_layout():
    project = QgsProject.instance()
    manager = project.layoutManager()
    name = "01_Mapa_Situacion"
    if manager.layoutByName(name):
        manager.removeLayout(manager.layoutByName(name))
    layout = QgsPrintLayout(project)
    layout.initializeDefaults()
    layout.setName(name)
    manager.addLayout(layout)
    # Karte
    map_item = QgsLayoutItemMap(layout)
    map_item.attemptMove(QgsLayoutPoint(5, 20, QgsUnitTypes.LayoutMillimeters))
    map_item.attemptResize(QgsLayoutSize(280, 175, QgsUnitTypes.LayoutMillimeters))
    canvas = iface.mapCanvas()
    map_item.setExtent(canvas.extent())
    layout.addLayoutItem(map_item)
    # Titel
    title = QgsLayoutItemLabel(layout)
    title.setText("Mapa de Situación y Localización")
    title.setFont(QFont("Arial", 18, QFont.Bold))
    title.attemptMove(QgsLayoutPoint(5, 5, QgsUnitTypes.LayoutMillimeters))
    title.attemptResize(QgsLayoutSize(200, 15, QgsUnitTypes.LayoutMillimeters))
    layout.addLayoutItem(title)
    # Skalierungsleiste
    scalebar = QgsLayoutItemScaleBar(layout)
    scalebar.setLinkedMap(map_item)
    scalebar.setStyle('Line Ticks Up')
    scalebar.setUnits(QgsUnitTypes.DistanceKilometers)
    scalebar.setNumberOfSegments(2)
    scalebar.attemptMove(QgsLayoutPoint(10, 185, QgsUnitTypes.LayoutMillimeters))
    layout.addLayoutItem(scalebar)
    # Nordpfeil
    north = QgsLayoutItemPicture(layout)
    north.setPicturePath(":/images/north_arrows/layout_default_north_arrow.svg")
    north.attemptMove(QgsLayoutPoint(270, 25, QgsUnitTypes.LayoutMillimeters))
    north.attemptResize(QgsLayoutSize(12, 12, QgsUnitTypes.LayoutMillimeters))
    layout.addLayoutItem(north)
    iface.openLayoutDesigner(layout)
    print('>>> Layout 01_Mapa_Situacion erstellt.')

# ---------------------------------------------------------------------------
# Hauptfunktion
# ---------------------------------------------------------------------------

def main():
    print('--- START AUTOMATISCHES QGIS‑KARTIERUNGS‑SCRIPT ---')
    add_wms_map()
    load_points()
    create_situacion_layout()
    # Weitere Layouts können analog hinzugefügt werden
    print('--- ENDE ---')

if __name__ == '__main__':
    main()
