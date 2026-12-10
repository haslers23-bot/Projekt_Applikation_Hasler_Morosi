# Funktionsgraphen-Trainer

Ein Lernprogramm für die Sekundarstufe I, mit dem Schülerinnen und Schüler den Zusammenhang zwischen **Funktionsgleichung und Graph** interaktiv üben. Schwerpunkt sind lineare Funktionen (Lehrplan 21), Parabeln gibt es als Zusatz.

Projekt Applikation HS26, Medien und Informatik, PH St.Gallen
Team: **Sarina Hasler** und **Tim Morosi**

![Startseite](screenshots/01_startseite.png)

## Was die App kann

**Zwei Richtungen**
* **Graph zeichnen:** Die Gleichung ist gegeben. In Teilschritten werden der besondere Punkt (y-Achsenabschnitt), drei Wertepaare und die Nullstelle ins Koordinatensystem geklickt. Danach wird der richtige Graph animiert eingeblendet und verglichen.
* **Gleichung ablesen:** Der Graph ist gegeben. m und q werden mit − und + eingestellt. Das Steigungsdreieck kann selbst eingezeichnet werden.

**Zwei Modi**
* **Üben:** Rückmeldung nach jeder Karte mit Punkten, allgemeiner Formel und einem Lerntipp passend zum Fehler.
* **Prüfung:** immer gemischt, Zeit läuft mit, Rückmeldung erst in der Auswertung.

**Weitere Funktionen**
* 4 Stufen: proportional, linear, linear mit Kommazahlen, Parabeln (Zusatz). Höhere Stufen werden nach guten Prüfungen freigeschaltet.
* Theorie zu Beginn und jederzeit aufrufbar, mit farbigen Bildern (m violett, q grün).
* Tipps direkt im Bild, jeder Tipp kostet 0,5 Punkte.
* «Mein Stand» mit Wochenübersicht (Karten, Prozent, Prüfungszeit).
* Sicht der Lehrperson: Klassenübersicht, Hausaufgaben erteilen, Resultate einzeln auswählen und als PDF speichern.

| Graph zeichnen | Gleichung ablesen |
| --- | --- |
| ![Graph zeichnen](screenshots/04_graph_zeichnen_rueckmeldung.png) | ![Gleichung ablesen](screenshots/05_gleichung_ablesen_dreieck.png) |

| Theorie | Lehrperson |
| --- | --- |
| ![Theorie](screenshots/08_theorie_linear.png) | ![Lehrperson](screenshots/10_lehrperson_auswahl.png) |

## Starten

1. Python 3 und Java 17 oder neuer installieren.
2. py5 installieren: `pip install py5`
3. Neben das Programm eine Datei `passwoerter.txt` legen, eine Zeile pro Person im Format `Name;Passwort`, für die Lehrperson `Lehrperson;Passwort`.
   Fehlt die Datei, gibt es die Testkonten `Test` / `1234` und `Lehrperson` / `1234`.
4. Programm starten: `python funktionsgraphen_trainer.py`

Die mitgelieferte `passwoerter.txt` enthält nur **erfundene Demo-Konten** (z. B. `Mia` / `Kaktus48`, `Lehrperson` / `LP2026`). Im echten Einsatz mit einer Klasse gehören Passwörter nicht auf GitHub.

Die Resultate werden in `lernstand.json` gespeichert, PDFs im Ordner `Resultate`. Diese Dateien sind wegen dem Datenschutz nicht auf GitHub (`.gitignore`).

## Aufbau des Codes

Das Programm ist eine einzige Datei mit 9 Abschnitten:

| Nr | Abschnitt | Inhalt |
| --- | --- | --- |
| 1 | Einstellungen | Farben, Stufen, Punkteregeln, Lerntipps |
| 2 | Zustand | Variablen, die sich ändern |
| 3 | Hilfsfunktionen | Rechnen, Umrechnen, Speichern |
| 4 | Zeichnen | Bausteine wie Knopf, Karte, Koordinatensystem, Graph |
| 5 | Aufgaben | Aufgaben erstellen, automatisch korrigieren |
| 6 | Theorie | Theorieseiten als Daten |
| 7 | Bildschirme | eine Funktion pro Seite der App |
| 8 | PDF | Resultate als PDF |
| 9 | py5 | Start, draw(), Maus, Tastatur |

Die gleichen Zeichenfunktionen zeichnen auf den Bildschirm und ins PDF (Parameter `g`).

## Einsatz von KI

Der Programmcode wurde mit **Claude (Anthropic)** erstellt. Idee, Lernziel, didaktischer Aufbau, Regeln, Layout-Skizze sowie alle Wünsche aus den Checkpoints kamen vom Team. Wir haben die App getestet, Fehler gemeldet und die Mathematik geprüft. Die vollständige **KI-Deklaration** mit Deklarationsmatrix, Prompts und Selbstverpflichtung steht oben im Code und bei jedem Abschnitt (`[KI]`).

Verwendete Bibliotheken: [py5](https://py5coding.org), jpype, Python-Standardbibliothek.
