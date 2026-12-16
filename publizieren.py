from pathlib import Path
import json,html
P=Path(__file__).parent
manifest=json.loads((P/'Quellen'/'Manifest.json').read_text(encoding='utf-8'))
urls={r['file']:r['url'] for r in manifest if r.get('url')}
s=(P/'Funkatlas_DE_V3.html').read_text(encoding='utf-8')
for name,url in urls.items():
    if name.endswith('.html'):
        s=s.replace('href="Quellen/'+name+'"','href="'+html.escape(url,quote=True)+'"')
        s=s.replace('"quelle": "Quellen/'+name+'"','"quelle": '+json.dumps(url))
s=s.replace('href="Quellen/Basisstationen.html"','href="https://www.bundesnetzagentur.de/DE/Fachthemen/Datenportal/1_Digitales_Telekommunikation/_svg_TK/TK_Mobilfunk/Funk-Basisstationen/Funk-Basisstationen.html"')
s=s.replace('V3.0 · AMTLICHER ORIGINALIMPORT','V3.0-VORABVERSION · AMTLICHER ORIGINALIMPORT')
s=s.replace("'<p><a href=\"Quellen/'+esc(x.file)+'\">'", "'<p><a href=\"'+esc(x.file.endsWith('.html')?x.url:'Quellen/'+x.file)+'\">'")
(P/'index.html').write_text(s,encoding='utf-8')
(P/'.nojekyll').write_text('',encoding='utf-8')
(P/'.gitignore').write_text('__pycache__/\n*.pyc\ncheck.js\nbrowser_test*\nQuellen/*.html\nFunkatlas_DE_V3.html\n',encoding='utf-8')
(P/'README.md').write_text("""# Funkatlas Deutschland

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
""",encoding='utf-8')
print('Publication prepared:',(P/'index.html').stat().st_size)
