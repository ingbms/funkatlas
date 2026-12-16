# Funkatlas Deutschland

Interaktiver statischer Frequenzatlas mit Schwerpunkt Deutschland. **V3.0-Vorabversion** – der deutsche Atlas wird noch vervollständigt.

**Online:** https://ingbms.github.io/funkatlas/

## Datenbasis
- Bundesnetzagentur: Frequenzplan August 2026, 753 Seiten, 1.997 extrahierte Planeinträge.
- Frequenzverordnung: 525 numerische Frequenzintervalle von 8,3 kHz bis 3 THz.
- 38 Allgemeinzuteilungen als amtliche Original-PDFs; SRD-Tabelle Vfg. 91/2025 teilweise automatisiert strukturiert, übrige Dokumente als durchsuchbarer Volltext.
- Leistungsangaben sind automatisch extrahierte Kandidaten, keine allgemeingültigen Grenzwerte für ein Frequenzband.

Die Frequenzzuweisung ist **keine Messung der tatsächlichen Belegung**. Unbekannte Werte werden nicht mit Null oder fiktiven Messdaten ersetzt.

## Nutzung
index.html im Browser öffnen; keine externen JS-Bibliotheken, keine Installation. Für offline verfügbare PDF-Quellen das Repository vollständig herunterladen.

## Quellen
- [FreqV Original](https://www.gesetze-im-internet.de/freqv/anlage.html)
- [Frequenzplan BNetzA](https://www.bundesnetzagentur.de/Frequenzplan)
- [Allgemeinzuteilungen](https://www.bundesnetzagentur.de/Allgemeinzuteilungen)
- Quellen/Manifest.json enthält Abruf-URLs und SHA-256-Prüfsummen.
- Amtliche Originaltexte und Dokumente sind als solche gekennzeichnet; etwaige Rechte Dritter bleiben unberührt.

## Projektstruktur
- index.html: veröffentlichte eigenständige Anwendung
- Atlas_V3_Template.html: Quellvorlage
- Daten/: extrahierte CSV-/JSON-Daten, Prüfberichte
- Quellen/: amtliche PDF-Originale und Downloadmanifest
- Python-Skripte: Abruf, Extraktion, Korrekturen und Erzeugung der HTML-Datei

## Noch offen
- Strukturierung und Prüfung sämtlicher Allgemeinzuteilungen inkl. Leistungsbedingungen, Fußnoten und Einzelfallgrenzen.
- Repräsentative reale Spektrummessungen, typische Sendeleistungen, Senderdichten und Duty-Cycles.
- EU-/USA-Vergleich (derzeit nicht befüllt).
- Vollständige Browser- und Regressionstests.
- Prüfung der automatisch extrahierten Leistungsparameter gegen die Originale.

Quellennachweise sind keine Garantie für Fehlerfreiheit. Rechtsverbindlich sind die amtlichen Originale.
