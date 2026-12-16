# Funkatlas Deutschland

**Ein unabhängiges, nicht amtliches Informations- und Visualisierungsprojekt zum Funkfrequenzspektrum in Deutschland.**

[Interaktiven Funkatlas öffnen](https://ingbms.github.io/funkatlas/)

**Entwicklungsstand: V3.0 – Vorabversion**

## Ziel des Projekts

Der Funkatlas soll einen möglichst umfassenden und verständlichen Überblick darüber geben, welchen Funkdiensten Frequenzbereiche zugewiesen sind, welche konkreten Anwendungen dort vorgesehen sind und welche technischen Nutzungsbedingungen gelten. Durch die interaktive Darstellung sollen Zusammenhänge, Mehrfachnutzungen und Unterschiede zwischen Frequenzbereichen leichter erkennbar werden als in umfangreichen tabellarischen Originaldokumenten.

Langfristig soll der Atlas auch die Untersuchung der tatsächlichen elektromagnetischen Umgebung unterstützen. Dabei sind regulatorische Frequenzzuweisungen, zulässige technische Parameter und empirisch gemessene Frequenzbelegungen ausdrücklich voneinander zu unterscheiden.

## Wichtiger Hinweis zum Charakter und zur Verlässlichkeit des Atlas

**Dieser Funkatlas ist keine amtliche Veröffentlichung und kein offizielles Auskunftssystem.** Er wird unabhängig erstellt und steht in keiner institutionellen Verbindung zur Bundesnetzagentur oder anderen Regulierungsbehörden.

Obwohl wesentliche Teile des Datenbestands auf amtlichen Originalquellen beruhen, handelt es sich um eine eigenständige Aufbereitung und Interpretation dieser Informationen. Die Übernahme offizieller Daten macht den daraus entstandenen Atlas nicht zu einem offiziellen Dokument.

Die Daten werden teilweise automatisiert extrahiert, normalisiert und visualisiert. Dabei können Übertragungs-, Zuordnungs-, Interpretations- und Darstellungsfehler entstehen. Auch wichtige Angaben, Ausnahmen, Fußnoten, besondere Nutzungsbedingungen, Änderungen oder individuelle Frequenzzuteilungen können fehlen oder nicht hinreichend berücksichtigt sein. Die Vollständigkeit, Richtigkeit und Aktualität aller Inhalte kann daher nicht gewährleistet werden.

Der Atlas dient der Information, Orientierung und technischen Untersuchung. Er ist insbesondere **kein Nachweis dafür, dass eine bestimmte Frequenz frei, verfügbar oder zur Aussendung zugelassen ist**. Für rechtliche oder betriebliche Entscheidungen sind die jeweils geltenden Vorschriften, amtlichen Originaldokumente und gegebenenfalls individuellen Frequenzzuteilungen maßgeblich.

## Aktueller geografischer Umfang

Derzeit konzentriert sich das Projekt ausschließlich auf **Deutschland**. Der besondere Untersuchungsbereich liegt zwischen 10 kHz und 6 GHz; die übergeordnete Darstellung reicht von 8,3 kHz bis 3 THz.

Eine spätere Erweiterung um europäische Frequenzzuweisungen und die Frequenzregelungen der USA ist möglich. Sie würde dem internationalen Vergleich dienen und nationale Besonderheiten sichtbar machen. Ein vollständiger Datenbestand für Europa oder die USA ist gegenwärtig nicht Bestandteil des Atlas. Zeitpunkt und Umfang einer solchen Erweiterung sind offen.

## Aktueller Datenbestand

| Datenquelle bzw. Datenbestand | Umfang der Vorabversion |
| --- | ---: |
| Frequenzzuweisungstabelle gemäß Frequenzverordnung | 525 numerische Frequenzintervalle |
| Frequenzplan der Bundesnetzagentur, Ausgabe August 2026 | 753 Seiten |
| Extrahierte Frequenzplaneinträge | 1.997 |
| Allgemeinzuteilungen als Original-PDF | 38 Dokumente |
| Frequenzplaneinträge mit extrahierten Leistungskandidaten | 447 |
| Einträge mit extrahierten Angaben zur Kanalbandbreite | 332 |
| Einträge mit extrahierten Angaben zum Kanalraster | 335 |

Die Zahlen beschreiben den vorhandenen Datenbestand bzw. die Ergebnisse der automatisierten Extraktion, nicht die Anzahl abschließend fachlich geprüfter Einträge. Insbesondere die Allgemeinzuteilungen liegen bislang nur teilweise als strukturierte Datensätze vor. Die Originaldokumente sind zusätzlich als Referenz verfügbar.

## Was der Atlas darstellt – und was nicht

| Information | Bedeutung |
| --- | --- |
| Frequenzzuweisung | Regulatorische Zuordnung eines Frequenzbereichs zu einem oder mehreren Funkdiensten. |
| Frequenznutzung im Plan | Vorgesehene oder dokumentierte Anwendungen; kein Beleg dafür, dass tatsächlich gesendet wird. |
| Zivile und militärische Nutzung | Zuordnung gemäß veröffentlichten Quellen; keine vollständige Erfassung nicht öffentlicher Nutzungen. |
| Passive Funkdienste und Sendeschutzbereiche | Beispielsweise Radioastronomie und passive wissenschaftliche Beobachtung. |
| Leistungsangaben | Extrahierte technische Grenzwerte bzw. Leistungskandidaten unter den jeweils geltenden Bedingungen. |
| Tatsächliche Frequenzbelegung | Nur anhand geeigneter Messdaten für einen bestimmten Ort, Zeitraum und definierte Messparameter bestimmbar. |

Ein regulatorisch zugewiesener Frequenzbereich muss weder durchgehend noch überall tatsächlich genutzt werden. Ebenso ist die maximale zulässige Sendeleistung nicht mit der tatsächlichen mittleren Sendeleistung, der empfangenen Feldstärke oder der Leistungsflussdichte gleichzusetzen.

Die Leistungsbezugsgrößen ERP, EIRP und PEP dürfen nicht ohne Berücksichtigung ihrer jeweiligen Definitionen miteinander verglichen werden. Unbekannte Werte werden nicht durch Nullwerte oder erfundene Messdaten ersetzt.

## Funktionen der Vorabversion

- Interaktive Frequenzdarstellung mit linearer oder logarithmischer Frequenzachse.
- Zoom, Verschiebung, Frequenzsuche und Filter nach Funkdiensten und Nutzungen.
- Visualisierung ziviler und militärischer Zuweisungen, passiver Dienste und Sendeschutzbereiche.
- Darstellung der im Frequenzplan dokumentierten Anwendungen und extrahierten Leistungsparameter.
- Bandbreitenbilanz und Analyse von Lücken in dokumentierten Plannutzungen.
- Durchsuchbare Originaltexte und Verweise auf die zugrunde liegenden Quellen.
- CSV-Export und SVG-Export im DIN-A3-Querformat.
- Import eigener Spektrummessdaten aus CSV-Dateien mit Angaben zu Messbedingungen und Detektionsschwellen.
- Lokale Nutzung ohne Server oder zusätzliche JavaScript-Bibliotheken.

## Grenzen und geplante Weiterentwicklung

Die aktuelle Version ist ein Arbeitsstand. Insbesondere folgende Aufgaben sind noch nicht vollständig abgeschlossen:

- Vollständige strukturierte Erfassung und fachliche Prüfung der Allgemeinzuteilungen, Ausnahmen und Fußnoten.
- Validierung der automatisch extrahierten Sendeleistungen, Kanalraster, Bandbreiten, Modulationsverfahren und Duty-Cycles.
- Ergänzung typischer tatsächlicher Sendeleistungen und belastbarer Senderdichten, soweit entsprechende Daten verfügbar sind.
- Integration öffentlich verfügbarer und eigener Spektrummessungen mit nachvollziehbaren Messparametern.
- Weitere Konsistenzprüfungen, Browser- und Regressionstests.
- Mögliche spätere Erweiterung auf Europa und die USA.

Eine flächendeckende, repräsentative Messung der tatsächlichen Frequenzauslastung in Deutschland ist derzeit nicht enthalten. Ob alle gewünschten Informationen öffentlich verfügbar sind, ist offen.

## Nutzung

Der Atlas kann direkt über [GitHub Pages](https://ingbms.github.io/funkatlas/) aufgerufen werden.

Für die lokale und netzunabhängige Verwendung kann das Repository vollständig heruntergeladen oder geklont werden. Anschließend wird die Datei `index.html` in einem aktuellen Webbrowser geöffnet. Die mitgelieferten PDF-Originale sind auch lokal verfügbar; externe Quellenlinks benötigen eine Internetverbindung.

## Primärquellen

- [Frequenzverordnung (FreqV) – Frequenzzuweisungstabelle](https://www.gesetze-im-internet.de/freqv/anlage.html)
- [Bundesnetzagentur – Frequenzplan](https://www.bundesnetzagentur.de/Frequenzplan)
- [Bundesnetzagentur – Allgemeinzuteilungen](https://www.bundesnetzagentur.de/Allgemeinzuteilungen)

Das [Quellenmanifest](Quellen/Manifest.json) dokumentiert die Abrufadressen und SHA-256-Prüfsummen der heruntergeladenen Originaldokumente. Die Prüfsummen ermöglichen eine Identitätsprüfung der Dateien, nicht die fachliche Validierung der daraus abgeleiteten Daten. Die im Repository enthaltenen amtlichen Originaldokumente sind von der eigenständigen Aufbereitung zu unterscheiden. Etwaige Rechte Dritter bleiben unberührt.

## Projektstruktur

| Datei / Verzeichnis | Inhalt |
| --- | --- |
| `index.html` | Veröffentlichte Webanwendung |
| `Atlas_V3_Template.html` | HTML-/JavaScript-Quellvorlage |
| `Daten/` | Extrahierte CSV- und JSON-Daten sowie Prüfberichte |
| `Quellen/` | PDF-Originale und Quellenmanifest |
| Python-Skripte | Datenabruf, Extraktion, Korrekturen und Erzeugung der Webanwendung |

## Fehlerhinweise und Ergänzungen

Sachlich begründete Korrekturen und Hinweise auf fehlende Informationen sind willkommen. Sie können über die [GitHub Issues](https://github.com/ingbms/funkatlas/issues) eingereicht werden. Hilfreich sind die betroffene Frequenz bzw. Eintragsnummer, die betreffende Quelle mit Dokumentstand und Seitenangabe sowie eine nachvollziehbare Beschreibung des Fehlers oder der Ergänzung.

Das Ziel ist eine zunehmend vollständige, nachvollziehbare und überprüfbare Informationsgrundlage – nicht der Ersatz amtlicher Auskünfte.
