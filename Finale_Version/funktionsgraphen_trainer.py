# =============================================================================
# KI-DEKLARATION  (gemäss Reglement «Einsatz von generativer KI», HS26)
# Projekt Applikation HS26, PH St.Gallen
# Team: Sarina Hasler und Tim Morosi
# =============================================================================
# Eingesetztes KI-System: Claude (Anthropic), über claude.ai,
# Modell Claude Opus 5.5, Zeitraum 23.09.2026 bis 14.12.2026.
# Kennzeichnung: Nach Absprache mit Beat Temperli pragmatisch gelöst.
# Die Deklarationsmatrix für jeden Abschnitt steht bei jedem Abschnitt zu Beginn.



# Deklarationsmatrix
# -----------------------------------------------------------------------------
# Arbeitsschritt               | KI-System | Beschreibung der Nutzung
# -----------------------------+-----------+-----------------------------------
# Ideenfindung und Konzeption  | keines    | Projektidee, Lernziel und didaktischer
#                              |           | Aufbau stammen vom Team (siehe
#                              |           | Eigenleistung unten).
#
# Erstellung von Programmcode  | Claude    | Nach der Projektskizze und der Ideenfindung: Bausteine vom Programmcode
#                              |           | durch Claude generiert: zuerst ein "Grundgerüst", danach
#                              |           | in vielen Schritten nach unseren Vorgaben
#                              |           | erweitert.
#
# Korrekturen von Code-        | Claude    | Allgemeine Verbesserungen gemäss unseren Vorgaben nach den Checkpoints
# Bausteinen                   |           | Fehlersuche und Korrekturen, z.B. leeres
#                              |           | PDF, Tipp-Text bei Parabeln,
#                              |           | Anmeldung mit passwoerter.txt, Fehler
#                              |           | beim Start (py5_tools, Interpreter).
#
# Interpretation von Code      | Claude    | Erklärungen zu einzelnen Zeilen und
#                              |           | Funktionen (z.B. global, lambda,
#                              |           | enumerate, zu_pixel), um den Code selbst
#                              |           | zu verstehen und erklären zu können.
#                              |           | Erstellung der Funktionsgraphen Academy (Übungstool/ Prüfungsvorbereitung)
#
# Erstellung von               | Claude    | Logo, Farben, Theorie mit Bildern,
# Visualisierungen             |           | Animation (Linien im Graphen), PDF-Layout
#
# Text- / Code-Formulierung    | Claude    | Kommentare im Code & ein Teil der Kommentare stammt vom Team.
#
# Überarbeitung und Korrektur  | Claude    | Code gekürzt und vereinfacht (weniger
#                              |           | Dateien, keine Doppelungen), Umsetzung
#                              |           | der Punkte aus Checkpoint 1 und 2.
#
# Weitere Einsatzbereiche      | Claude    | Anleitungen für GitHub und PyCharm,
#                              |           | Prüfungsvorbereitung (Fragen, Begriffe)
# -----------------------------------------------------------------------------
#
# EIGENLEISTUNG DES TEAMS
# -----------------------------------------------------------------------------
# Den Code hat Claude geschrieben. Was die App können soll und wie sie aufgebaut
# ist, haben wir vorgegeben. Wir haben Schritt für Schritt programmiert: Wunsch
# formulieren, Claude setzt um, wir testen, wir verbessern mit neuen Vorgaben.
#
# Idee und Didaktik
#   * Projektidee und Lernziel: Zusammenhang Gleichung und Graph (Lehrplan 21)
#   * zwei Richtungen (Graph zeichnen, Gleichung ablesen), Übung und Prüfung
#   * Teilschritte beim Zeichnen: besonderer Punkt, Wertepaare, Nullstelle
#   * Theorie zu Beginn und jederzeit aufrufbar, Lerntipp je nach Fehler
#   * Tipps kosten Punkte, Zeit nur bei Prüfungen
# Regeln und Inhalte
#   * Stufen (proportional, linear, Kommazahlen, Parabeln als Zusatz)
#   * 3 Wertepaare statt 5, Punkteverteilung, Prüfungen immer gemischt
#   * Freischalten der Stufen nach guten Prüfungen (80 %)
#   * Rollen Kind und Lehrperson, Hausaufgaben, Wochenübersicht
#   * PDF statt Mail (Datenschutz), Lehrperson wählt die Dokumente aus
# Gestaltung
#   * Layout-Skizze (dunkles Petrol, helle Karten, oranger Streifen)
#   * Rückmeldungen zum Aussehen nach dem Testen («nicht so KI-haft»)
# Vorgehen und Kontrolle
#   * Verbesserungsliste nach dem 1. Entwurf, Prompts Schritt für Schritt,
#     Abschnitt für Abschnitt, mit unseren Vorgaben
#   * Auswahl und Begründung der Checkpoint-Rückmeldungen und Einbindung in den Code
#   * individuelle Anpassungen und Verbesserungen im Code
#   * Testen der App, Fehler finden und melden, Mathematik prüfen
#   * eigene Kommentare im Code, GitHub, Präsentation
# -----------------------------------------------------------------------------
#
# Fremdbibliotheken:
#   py5 (Zeichnen, Fenster, PDF), jpype (Zugriff auf Java in scharf_zeichnen),
#   Python-Standardbibliothek (json, math, os, random, subprocess, sys, datetime).
#
# Selbstverpflichtung:
#   * Reflexion der KI-Funktionen: Wir haben uns mit den Möglichkeiten und Grenzen
#     des Systems auseinandergesetzt, um Funktionsweise und Risiken zu verstehen.
#   * Kennzeichnungspflicht: Alle mit KI erstellten Code-Teile und Texte sind in
#     dieser Deklaration, mit «[KI]» bei jedem Abschnitt und im geteilten Chat
#     nachvollziehbar gekennzeichnet.
#   * Inhaltsprüfung: Wir haben den Code auf Lauffähigkeit, die Mathematik auf
#     Richtigkeit und die Inhalte auf fachliche Relevanz geprüft.
#   * Autor:innen-Verantwortung: Wir übernehmen die volle Verantwortung für alle
#     Inhalte und Aussagen in dieser Arbeit.
# =============================================================================

# =============================================================================
# FUNKTIONSGRAPHEN-TRAINER  (Sarina Hasler und Tim Morosi, PHSG, HS26)
# =============================================================================
# AUFBAU in 9 Abschnitten:
#   1. Einstellungen      feste Werte: Farben, Grössen, Stufen, Punkte, Tipps
#   2. Zustand            Variablen, die sich ändern: wer angemeldet ist, welche Karte ...
#   3. Hilfsfunktionen    kleine Rechen und Speicherfunktionen
#   4. Zeichnen           Bausteine: Text, Knopf, Karte, Koordinatensystem, Graph
#   5. Aufgaben           Karte erstellen, bewerten, Serie starten und beenden
#   6. Theorie            Inhalt der Theorieseiten
#   7. Bildschirme        jede Seite der App (Login, Startseite, Aufgabe, ...)
#   8. PDF                Resultate als PDF speichern
#   9. py5                Start, draw() 60 Mal pro Sekunde, Maus und Tastatur
# =============================================================================

import json # Lernstand und Husi als Datei speichern/ laden
import math # Rechnungen (Parabeln & Steigungen)
import os # Alle Dateien liegen im gleichen Ordner wie unser Programm
import random # zufällige Aufgaben
import subprocess # unser Programm startet ein anderes Programm (z.B. Datei-Explorer, um den Ordner Resultate zu öffnen)
import sys # Abfrage Betriebssystem
from datetime import datetime, timedelta # für Husi also Daten und Fristen

# Unter Windows soll Java das Fenster nicht selbst vergrössern (das macht es unscharf).
if sys.platform.startswith("win"): # Name Betriebssystem (Windows)
    import py5_tools  # Zusatzmodul von py5 für Einstellungen vor dem Start
    py5_tools.add_options("-Dsun.java2d.uiScale=1") # Macht das Fenster nicht grösser, als wir gezeichnet haben
import py5  # py5 laden: damit zeichnen wir alles

# --- 1. Einstellungen --------------------------------------------------------
# [KI] Code: Claude. Unser Prompt (sinngemäss):
#   «Stufen: proportional, linear, Kommazahlen, Parabeln als Zusatz. 3 Wertepaare
#    statt 5. Stufe 2 nach 2, Stufe 3 nach 3, Stufe 4 nach 5 gemischten Prüfungen
#    mit 80 %. Farben wie in unserer Skizze, nicht so KI-haft.»
#   Unsere Vorgaben: Lerninhalte nach Lehrplan 21, Punkte- und Freischaltregeln, Farben.
ORDNER = os.path.dirname(os.path.abspath(__file__)) # Finden von der Dateien und Ordner (unabhängig vom Ort: Programm-Start)
PASSWOERTER = os.path.join(ORDNER, "passwoerter.txt")  # Pfad zur Passwortliste
LERNSTAND = os.path.join(ORDNER, "lernstand.json")  # Pfad zur Datei mit allen gespeicherten Serien
HAUSAUFGABE = os.path.join(ORDNER, "hausaufgabe.json")  # Pfad zur Datei mit der aktuellen Hausaufgabe
RESULTATE = os.path.join(ORDNER, "Resultate")  # Ordner, in den die PDFs kommen

BREITE, HOEHE = 1200, 760        # Fläche wird auf den Bildschirm skaliert

HINTERGRUND = (22, 84, 96)       # dunkles Petrol
KOPF = (34, 100, 113)            # Kopfzeile
KARTE = (245, 247, 249)          # helle Karten
AKZENT = (240, 148, 72)          # Orange für Streifen und Knöpfe
HELLTEXT = (196, 222, 228)       # Text auf dunklem Grund
WEISS = (255, 255, 255)  # Weiss
TINTE = (36, 40, 52)  # fast Schwarz für normalen Text
GRAU = (110, 118, 132)  # Grau für Nebensachen
LINIE = (200, 213, 229)  # Hellgrau-blau für Ränder und Linien
HELL = (232, 238, 243)  # sehr helles Grau, z. B. Knopf mit Maus darüber
PETROL = (28, 96, 108)  # Petrol für Titel und gewählte Knöpfe
BLAU = (38, 80, 170)             # richtiger Graph
ORANGE = (212, 118, 26)          # eigene Punkte und Wertepaare
GRUEN = (34, 135, 80)            # q und Scheitelpunkt
VIOLETT = (128, 70, 170)         # m, a und Steigungsdreieck
ROT = (200, 60, 50)              # Nullstelle

# Koordinatensystem von -6 bis 6, eine Einheit = 50 Pixel
KS_X, KS_Y, KS_GROESSE, EINHEIT = 60, 110, 600, 50  # Ecke oben links (60 | 110), 600 Pixel gross, 1 Einheit = 50 Pixel
PANEL_X = 700 # Beginn der rechten Spalte (Theorie & Aufgaben)
# Schlüssel (z.B. 1 oder "zeichnen") wird im Code benutzt, den Text dahinter sehen die SuS auf dem Bildschirm
STUFEN = {1: "Proportional: y = m·x", 2: "Linear: y = m·x + q",  # die 4 Stufen: Nummer -> Name
          3: "Linear mit Kommazahlen", 4: "Parabeln"}  # Fortsetzung der Liste
RICHTUNG = {"zeichnen": "Graph zeichnen", "ablesen": "Gleichung ablesen",  # die 3 Richtungen: Name im Code -> Text auf dem Knopf
            "gemischt": "Gemischt"}  # Fortsetzung der Liste
WERTEPAARE = 3 # so viele Punkte setzt man beim Zeichnen
PUNKTE_WERTEPAARE = {0: 0, 1: 0.5, 2: 1, 3: 2}  # Punkte für richtige Wertepaare: 0 richtig = 0 P, 1 = 0,5 P, 2 = 1 P, 3 = 2 P
# Freischalten: Stufe 2 nach 2, Stufe 3 nach 3, Stufe 4 nach 5 gemischten Prüfungen
# mit mindestens 80 % in der Stufe davor. Stufe 1 ist immer frei.
FREI_NACH, FREI_PROZENT = {2: 2, 3: 3, 4: 5}, 80  # wie viele gute Prüfungen pro Stufe, mindestens 80 %

M_WERTE = [-3, -2.5, -2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2, 2.5, 3] # ohne 0 (m = 0 wäre eine flache Linie)
Q_WERTE = [i / 2 for i in range(-10, 11)]  # q von −5 bis 5 in halben Schritten (−5, −4,5, ... 5)
GANZ = list(range(-5, 6)) #für Scheitelpunkt
# Gleichung ablesen: welche Werte man einstellt (Name, mögliche Werte, Punkte)
PARAMETER = {"prop": [("m", M_WERTE, 4)],  # Proportional: nur m, bis 4 Punkte
             "gerade": [("m", M_WERTE, 2), ("q", Q_WERTE, 2)],  # Gerade: m und q, je 2 Punkte
             "parabel": [("a", [-1, 1], 1), ("d", GANZ, 1.5), ("e", GANZ, 1.5)]}  # Parabel: a, d und e
FARBE = {"m": VIOLETT, "a": VIOLETT, "q": GRUEN, "d": GRUEN, "e": GRUEN}  # Farbe jedes Buchstabens: m und a violett, q, d und e grün
THEORIESEITE = {"prop": 1, "gerade": 2, "parabel": 3}  # welcher Theorie-Reiter zu welchem Typ gehört

# Lerntipps nach einem Fehler: Stichwort -> Tipp-Text
LERNTIPPS = {  # Wörterbuch: Stichwort -> Tipp
    "q": "q ist der y-Achsenabschnitt: Setze x = 0 ein, dann kommt y = q heraus.",
    "x1": "Setze x = 1 ein. Bei y = m·x kommt dann y = m heraus.",
    "m": "Steigungsdreieck: 1 nach rechts, dann senkrecht bis zum Graphen. Diese Höhe ist m.",
    "vorzeichen": "Achte auf das Vorzeichen: Fällt die Gerade, ist m negativ.",
    "nullstelle": "Bei der Nullstelle ist y = 0. Setze y = 0 ein und rechne x aus.",
    "wertepaare": "Rechne mit einer Wertetabelle genaue Punkte aus, z. B. für x = −2, 0 und 2.",
    "scheitel": "Bei y = a·(x − d)² + e ist der Scheitel S(d | e). (x − 2) heisst d = 2.",
    "a": "a = 1: Die Parabel ist nach oben offen. a = −1: nach unten offen.",
}  # Ende
# Kurze Fehlernamen für das PDF (gleiche Stichwörter)
FEHLER_NAME = {"q": "y-Achsenabschnitt", "x1": "Punkt bei x = 1", "m": "Steigung m",  # Stichwort -> kurzer Name
               "vorzeichen": "Vorzeichen von m", "nullstelle": "Nullstelle",
               "wertepaare": "Wertepaare", "scheitel": "Scheitelpunkt", "a": "Öffnung a"}
# Zwei Tipps beim Ablesen, je nach Art der Funktion (1. Tipp, 2. Tipp)
TIPP_TEXT = {  # Wörterbuch: Typ -> (Tipp 1, Tipp 2)
    "gerade": ("q ist dort, wo die Gerade die y-Achse schneidet.",
               "1 nach rechts, dann bis zur Geraden: Das ist m."),
    "parabel": ("Der Scheitel S(d | e) ist der tiefste oder höchste Punkt.",
                "Vom Scheitel 1 nach rechts geht es a nach oben (oder unten)."),
}  # Ende
TIPP_TEXT["prop"] = TIPP_TEXT["gerade"]  # Proportional hat die gleichen Tipps wie die Gerade

# --- 2. Zustand --------------------------------------------------------------
# [KI] Code: Claude. Unser Prompt (sinngemäss):
#   «Anmeldung mit Name und Passwort für Kinder und Lehrperson. Die Lehrperson
#    gibt Hausaufgaben. Beim ersten Start zuerst die Theorie zeigen.»
#   Unsere Vorgaben: Rollen Kind und Lehrperson, Hausaufgabe, Ablauf beim Start.
skala, rand_x, rand_y = 1, 0, 0  # wie stark und wohin die Zeichenfläche verschoben wird
SCHRIFT = FETT = None # Schriften, werden in setup() geladen
bildschirm = "login"              # welcher Bildschirm gerade zu sehen ist
zurueck_zu = "menue"             # wohin «Zurück» in der Theorie führt
knoepfe = []                     # alle Knöpfe des aktuellen Bildes: (x, y, b, h, aktion)
hinweis, hinweis_bis = "", 0  # kurze Meldung unten und bis wann sie sichtbar bleibt

# Startzustand: Login und Theorie
# Beim Start ist nichts getippt, niemand eingeloggt und die Theorie noch nicht gesehen.
konten = {} # "mia" -> ("Mia", "Kaktus48")
eingabe = {"name": "", "passwort": ""}  # was in den Feldern Name und Passwort steht
aktives_feld, meldung = "name", ""  # in welches Feld getippt wird, Fehlermeldung beim Anmelden
schueler = ""  # Name des angemeldeten Kindes
theorie_gesehen = False  # hat das Kind die Theorie schon gesehen?
theorie_seite = 0  # welcher Theorie-Reiter offen ist (0 = Bedienung)

einst = {"modus": "ueben", "stufe": 1, "richtung": "gemischt", "anzahl": 5} #Anfangszustand
aufgabe = None                   # aktuelle Karte
nummer = 0  # Nummer der aktuellen Karte
karten = []                      # gelöste Karten der laufenden Serie
lernstand = []                   # alle gespeicherten Serien
letzte_serie = None  # die zuletzt beendete Serie (für die Auswertung)
auswahl = set()                  # ausgewählte Dokumente (mit Haken)
seite = 0  # Seite in der Dokumentliste
filter_name = None  # Lehrperson: nur Dokumente dieses Kindes zeigen (None = alle)

hausaufgabe = None               # aktuelle Hausaufgabe der Lehrperson
ha_entwurf = {"stufe": 2, "richtung": "gemischt", "anzahl": 10}  # Einstellungen, die die Lehrperson für die Hausaufgabe wählt
ha_laeuft = None                 # gerade wird die Hausaufgabe gelöst

# --- 3. Hilfsfunktionen ------------------------------------------------------
# [KI] Code: Claude. Unser Prompt (sinngemäss):
#   «Möglichst wenig Dateien, alles Unnötige und Doppelte löschen, aber der Code
#    muss funktionieren und gleich aussehen.»
#   Unsere Vorgaben: eine einzige Datei, Freischaltregel, eigene Kommentare.
# ganze Zahlen ohne Komma, Komma statt Punkt,
# richtiges Minuszeichen.
def zahl(z): #
    z = round(z, 2) # auf 2 Stellen runden
    t = str(int(z)) if z == int(z) else str(z).replace(".", ",") # ganze Zahl? ohne Komma & tausche Punkt gegen Komma
    return t.replace("-", "−") # kurzes Minus -> langes Minus

# Rechnet y aus, wenn man x einsetzt.
# f ist ein Wörterbuch, z.B. {"typ": "gerade", "m": 2, "q": 1}. Mit f["m"] holt man den Wert von m.
def wert(f, x): # f = die Funktion, x = der eingesetzte Wert
    if f["typ"] == "parabel":  # ist es eine Parabel?
        return f["a"] * (x - f["d"]) ** 2 + f["e"] # Parabel: y = a·(x − d)² + e
    return f["m"] * x + f["q"]  # Gerade: y = m·x + q

# Gleichung als Liste von (Text, Farbe): m und a violett, q, d und e grün (baut Gleichung Stück für Stück auf)
# Beispiel: y = 2x + 1  -> [("y = ", schwarz), ("2", violett), ("x", schwarz), (" + ", schwarz), ("1", grün)]
def gleichung_teile(f):
    if f["typ"] == "parabel":  # Parabel: y = a·(x − d)² + e
        a, d, e = f["a"], f["d"], f["e"]  # die drei Werte holen
        t = [("y = ", TINTE)] + ([("−", VIOLETT)] if a < 0 else [])  # bei a = −1 ein Minus davor
        if d == 0:  # d = 0?
            t.append(("x²", TINTE))   # d = 0: nur x²
        else: # sonst (x − d)², Vorzeichen umgedreht
            t += [("(x " + ("− " if d > 0 else "+ "), TINTE), (zahl(abs(d)), GRUEN), (")²", TINTE)]  # (x − d)² oder (x + d)²
    else:  # Gerade: y = m·x + q
        m, e = f["m"], f["q"] # q heisst hier e, damit der letzte Teil für beide gilt
        t = [("y = ", TINTE)]  # Gleichung beginnt mit «y = »
        if m != 1:   # bei m = 1 schreibt man nur «x», nicht «1x»
            t.append(("−" if m == -1 else zahl(m), VIOLETT)) # bei m = −1 nur «−x»
        t.append(("x", TINTE))  # das x kommt immer
    if e:  # letzte Zahl nur, wenn sie nicht 0 ist
        t += [(" − " if e < 0 else " + ", TINTE), (zahl(abs(e)), GRUEN)] # Am Schluss kommt die Zahl hinten (q bei der Geraden, e bei der Parabel), aber nur, wenn sie nicht 0 ist.
    return t # fertige Liste zurückgeben

def formel_teile(typ): # Formel wird in Stücke zerlegt, jedes Stück mit einger Farbe
    if typ == "parabel":  # Parabel: allgemeine Formel
        return [("y = ", TINTE), ("a", VIOLETT), (" · (x − ", TINTE), ("d", GRUEN),  # y = a · (x − d)² + e, Stück für Stück
                (")² + ", TINTE), ("e", GRUEN)]  # Fortsetzung
    # Alle anderen Type beginnen mit y= m*x
    t = [("y = ", TINTE), ("m", VIOLETT), (" · x", TINTE)]  # Startstück
    # Bei Geraden: + q, Proportionale: -
    return t + [(" + ", TINTE), ("q", GRUEN)] if typ == "gerade" else t  # Gerade: + q anhängen, proportional: nichts


def besonderer_punkt(f):  # Welcher Punkt ist der wichtige Startpunkt? Gibt x, y und Namen zurück
    if f["typ"] == "prop":  # proportional?
        return 1, f["m"], "Punkt bei x = 1" # bei x= 1 ist y = m
    if f["typ"] == "gerade":  # Gerade?
        return 0, f["q"], "y-Achsenabschnitt" # bei x= 0 ist y = q
    return f["d"], f["e"], "Scheitelpunkt" # Parabel

# Startpunkt für die Tipps
def basis(f): #
    """Startpunkt für die Tipps: (0 | q) oder der Scheitel.""" # Parabel: starte bei Scheitel und sonst: Starte bei (0|q)
    return (f["d"], f["e"]) if f["typ"] == "parabel" else (0, f["q"])  # Parabel: Scheitel (d | e), sonst (0 | q)


def nullstellen(f):  # Gibt die Nullstellen als Liste zurück
    if f["typ"] == "parabel":  # Parabel hat zwei Nullstellen
        # So weit liegen die Nullstellen links und rechts vom Scheitel
        w = math.sqrt(-f["e"] / f["a"])  # Wurzel aus −e : a
        # Wir gehen von der Mitte 'd' aus einmal 'w' nach links (minus)...
        return [f["d"] - w, f["d"] + w]  # eine Nullstelle links, eine rechts
    # Es ist keine Parabel, sondern eine gerade Linie (y = m*x + q)
    # Eine gerade Linie schneidet die x-Achse nur einmal. Diese Formel berechnet den Punkt
    return [-f["q"] / f["m"]]  # aus 0 = m·x + q folgt x = −q : m

# Rechnet Koordinaten (z. B. x=2, y=3) in Bildschirm-Pixel um.
def zu_pixel(x, y):
    return KS_X + 300 + x * EINHEIT, KS_Y + 300 - y * EINHEIT  # Mitte des Koordinatensystems ist bei +300; y geht am Bildschirm nach unten, darum minus

# Macht genau das Gegenteil von oben: Rechnet Pixel auf dem Bildschirm ( in Punkt)
def zu_welt(px, py):
    return (px - KS_X - 300) / EINHEIT, (KS_Y + 300 - py) / EINHEIT  # Umkehrung von zu_pixel

# Findet heraus, wo die Maus gerade auf der Zeichenfläche ist.
def maus():
    """Mausposition auf der Zeichenfläche (Skalierung herausgerechnet)."""
    return (py5.mouse_x - rand_x) / skala, (py5.mouse_y - rand_y) / skala  # Rand abziehen und durch die Vergrösserung teilen

# Prüft, ob der Mauszeiger gerade über einem bestimmten Rechteck (z.B einem Button) schwebt
def maus_ueber(x, y, b, h):
    mx, my = maus()  # Mausposition holen
    return x <= mx <= x + b and y <= my <= y + h  # True, wenn die Maus innerhalb vom Rechteck ist

# Verwandelt eine Sekunden-Zahl (z.B 125) in eine Zeitangabe (z.B "2:05 min")
def zeit(sekunden):
    return f"{int(sekunden // 60)}:{int(sekunden % 60):02d} min" # // 60 berechnet die vollen Minuten, % 60 berechnet die restlichen Sekunden

# Berechnet die erreichte Prozentzahl aus allen bisherigen Aufgaben in der Liste
# Da es pro Aufgabe maximal 4 Punkte gibt, ergibt (Punkte / Anzahl Aufgaben) * 25 genau 100 %
def prozent(liste):
    return round(25 * sum(a["ergebnis"][0] for a in liste) / len(liste)) if liste else 0 # Leere Liste:0, damit nicht durch 0 geteilt wird

# Sucht heraus, welchen Fehler-Tipp man am häufigsten bekommen hat
# 1. Zeile: Sammelt alle Tipps aus den Ergebnissen (leere weglassen)
# 2. Zeile: Zählt, welcher Tipp am öftesten vorkommt und gibt diesen zurück (sonst None)
def haeufigster_tipp(liste):
    tipps = [a["ergebnis"][2] for a in liste if a["ergebnis"][2]]  # Liste aller Lerntipps
    return max(set(tipps), key=tipps.count) if tipps else None  # der häufigste, oder None wenn es keinen gibt

# Datum der Serie als Datum (zum Sortieren und für die Wochenübersicht)
def datum(s):
    return datetime.fromisoformat(s["datum"])  # Text wie «2026-11-23T10:15:00» in ein Datum verwandeln

# Eindeutige Kennung einer Serie: Name + Zeit, z.B "Mia2026-11-11T10:22:43"
def schluessel(s):
    return s["name"] + s["datum"]  # Name und Datum zusammenhängen

# Art der Serie als Text: Hausaufgabe, Übung oder Prüfung
def art_name(s):
    if s.get("hausaufgabe"):  # gehört die Serie zu einer Hausaufgabe?
        return "Hausaufgabe"  # dann heisst sie Hausaufgabe
    return "Übung" if s["modus"] == "ueben" else "Prüfung"  # sonst Übung oder Prüfung

# Alle Kinder aus der Passwortliste, ohne Lehrperson und Testkonto
def klasse():
    return [n for n, _ in konten.values() if n.lower() not in ("lehrperson", "test")]  # n = Name; _ = Passwort (brauchen wir hier nicht)

# Alle Karten aus mehreren Serien in eine Liste packen
def karten_von(serien):
    return [a for s in serien for a in s["karten"]]  # aus jeder Serie s jede Karte a nehmen

# Zeit zusammenzählen, aber nur bei Prüfungen
def pruefzeit(serien):
    return sum(a["zeit"] for s in serien if s["modus"] == "pruefung" for a in s["karten"])  # Zeit aller Karten aus Prüfungen addieren

# Zählt: Wie viele gemischte Prüfungen mit mindestens 80 % hat dieses Kind in dieser Stufe?
def gute_pruefungen(stufe):
    return sum(1 for s in lernstand if s["name"] == schueler and s["modus"] == "pruefung"  # zählt Serien von diesem Kind, die eine Prüfung sind ...
               and s["stufe"] == stufe and s.get("richtung", "gemischt") == "gemischt"  # ... in dieser Stufe und gemischt ...
               and prozent(s["karten"]) >= FREI_PROZENT) # mind. 80%

# Ist eine Stufe frei? Ja, wenn: Stufe 1, oder genug gute Prüfungen in der Stufe davor,
# oder die Lehrperson hat in dieser Stufe eine Hausaufgabe gegeben
def stufe_frei(stufe):
    return (stufe not in FREI_NACH or gute_pruefungen(stufe - 1) >= FREI_NACH[stufe]  # Stufe 1 ist nicht in FREI_NACH, also immer frei
            or bool(hausaufgabe and hausaufgabe["stufe"] == stufe))  # Hausaufgabe in dieser Stufe schaltet sie auch frei

# Hinweis für gesperrte Stufen, z.B "Stufe 3: frei nach 3 ... (2 von 3)"
def frei_text(stufe):
    n = FREI_NACH[stufe]  # wie viele gute Prüfungen es braucht
    return (f"Stufe {stufe}: frei nach {n} gemischten Prüfungen in Stufe {stufe - 1} "  # Text zusammenbauen
            f"mit {FREI_PROZENT} % ({min(gute_pruefungen(stufe - 1), n)} von {n})")  # min(...): nie mehr als n anzeigen, z. B. nicht «4 von 3»

# Hausaufgabe (h) als Text, z.B "Stufe 2 (Linear: y = m·x + q), Gemischt, 10 Karten"
def ha_text(h):
    return f"Stufe {h['stufe']} ({STUFEN[h['stufe']]}), {RICHTUNG[h['richtung']]}, {h['anzahl']} Karten"  # f-String: Werte in {} werden eingesetzt

# Hat dieses Kind die aktuelle Hausaufgabe schon gemacht?
# Ja, wenn es eine Serie mit genau dieser Hausaufgabe gibt
def ha_erledigt(name):
    return bool(hausaufgabe) and any(s.get("hausaufgabe") == hausaufgabe["datum"] and # bool= Gibt es Hausaufgaben?
                                     s["name"] == name for s in lernstand)  # ... vom richtigen Kind

# Speichert Daten (z.B den Lernstand) als JSON-Datei
# "w"                = Datei neu schreiben (was vorher drin war, wird ersetzt)
# encoding="utf-8"   = Sprache der Datei, damit ä, ö, ü richtig gespeichert werden
def speichern(pfad, daten):
    with open(pfad, "w", encoding="utf-8") as datei:  # Datei öffnen; with schliesst sie am Ende automatisch
        json.dump(daten, datei, ensure_ascii=False, indent=1)  # Daten hineinschreiben; ensure_ascii=False lässt ä, ö, ü stehen; indent=1 macht es lesbar

# Lädt eine JSON-Datei. Gibt es sie noch nicht, kommt der Standardwert zurück
# (z.B eine leere Liste), damit das Programm nicht abstürzt
def laden(pfad, standard):
    if not os.path.exists(pfad):  # Datei gibt es nicht?
        return standard  # dann Standardwert zurückgeben
    with open(pfad, encoding="utf-8") as datei:  # Datei zum Lesen öffnen
        return json.load(datei)  # Inhalt lesen und zurückgeben

# Zeigt unten eine kurze Meldung (z.B «PDF gespeichert») für 4 Sekunden
# millis() = Millisekunden seit Programmstart, + 4000 = in 4 Sekunden
def zeige_hinweis(t):
    global hinweis, hinweis_bis  # diese Variablen ausserhalb der Funktion ändern
    hinweis, hinweis_bis = t, py5.millis() + 4000  # Text merken und Zeitpunkt, bis wann er sichtbar ist

# Wechselt den Bildschirm, z.B gehe("menue"). Die Seite in Listen beginnt wieder bei 1.
def gehe(ziel):
    global bildschirm, seite  # diese Variablen ausserhalb der Funktion ändern
    bildschirm, seite = ziel, 0  # neuen Bildschirm merken, Seite auf 0

# --- 4. Zeichnen -----------------------------
# [KI] Code: Claude. Unser Prompt (sinngemäss):
#   «Layout wie unser Bild: dunkles Petrol, helle Karten, oranger Streifen. Zahlen
#    zentrieren, kein KI-Pfeil. Beim Zeichnen die Punkte automatisch verbinden.»
#   Unsere Vorgaben: Layout-Skizze, Rückmeldungen zum Aussehen nach dem Testen.
# Schreibt einen Text. x, y = Position, groesse = Schriftgrösse, fett = dicke Schrift.
# mitte=True: y ist die Mitte des Textes (für Zahlen in Kreisen und Kästchen).
def text(t, x, y, groesse=16, farbe=TINTE, ausrichtung=py5.LEFT, fett=False, g=py5, mitte=False):
    t = str(t)                                       # auch Zahlen in Text verwandeln
    g.text_font(FETT if fett else SCHRIFT, groesse)  # Schrift und Grösse wählen
    g.fill(*farbe)                                   # Textfarbe
    if mitte:  # soll y die Mitte des Textes sein?
        # Wie weit die Grundlinie unter der Mitte liegt, hängt von den Zeichen ab:
        if any(c.isupper() or c.isdigit() or c in "()|" for c in t): # Hat der Text mindestens ein grosses Zeichen?
            hoehe = 0.36                 # Grossbuchstaben und Ziffern sind hoch
        elif t in ("+", "−", "±", "="):  # ist es nur ein Rechenzeichen?
            hoehe = 0.30                 # Rechenzeichen liegen etwas tiefer
        else:  # sonst: nur Kleinbuchstaben
            hoehe = 0.26                 # Kleinbuchstaben sind niedriger
        g.text_align(ausrichtung, py5.BASELINE)      # y = Grundlinie (Unterkante der Buchstaben)
        g.text(t, x, y + groesse * hoehe)  # Text schreiben, Grundlinie etwas unter der Mitte
    else:  # sonst: y ist die Oberkante
        g.text_align(ausrichtung, py5.TOP)           # y = Oberkante des Textes
        g.text(t, x, y)  # Text schreiben


# Längerer Text mit automatischem Zeilenumbruch in einem Kasten (Breite b, Höhe h).
def absatz(t, x, y, b, h, groesse=15, farbe=TINTE, g=py5):
    g.text_font(SCHRIFT, groesse)  # normale Schrift in dieser Grösse
    g.fill(*farbe)  # Textfarbe
    g.text_align(py5.LEFT, py5.TOP)  # links und oben ausrichten
    g.text(t, x, y, b, h)  # mit Breite b und Höhe h bricht py5 die Zeilen selbst um


# Schreibt farbige Stücke nebeneinander, z.B die Gleichung aus gleichung_teile().
def bunter_text(teile, x, y, groesse, ausrichtung=py5.LEFT, fett=False, g=py5):
    g.text_font(FETT if fett else SCHRIFT, groesse)  # Schrift wählen
    if ausrichtung == py5.CENTER:                    # zentriert: um die halbe Gesamtbreite nach links
        x -= sum(g.text_width(t) for t, _ in teile) / 2 # die Farbe braucht es hier nicht
    for t, farbe in teile: # jedes Stück nehmen: Text t und seine Farbe
        text(t, x, y, groesse, farbe, fett=fett, g=g)  # dieses Stück an der Stelle x schreiben
        x += g.text_width(t)  # x um die Breite des Stücks nach rechts schieben,
         # damit das nächste Stück direkt daneben steht

# Zeichnet einen Knopf und merkt sich, was beim Klick passieren soll (aktion).
# gewaehlt = ausgewählte Möglichkeit (petrol), haupt = wichtigster Knopf (orange),
# aktiv=False = ausgegraut, man kann nicht klicken.
def knopf(beschriftung, x, y, b, h, aktion=None, gewaehlt=False, aktiv=True, groesse=17,
          haupt=False):
    darueber = maus_ueber(x, y, b, h)                # ist die Maus gerade über dem Knopf?
    hinter, schrift = WEISS, TINTE                   # normale Farben: weiss mit dunkler Schrift
    if not aktiv:  # nicht aktiv?
        hinter, schrift = (226, 232, 238), (160, 170, 184)   # grau
    elif haupt:  # Hauptknopf?
        hinter, schrift = ((226, 132, 58) if darueber else AKZENT), WEISS   # orange, dunkler bei Maus
    elif gewaehlt:  # ausgewählt?
        hinter, schrift = PETROL, WEISS              # ausgewählt: petrol
    elif darueber:  # Maus darüber?
        hinter = HELL                                # Maus darüber: leicht grau
    py5.stroke(*LINIE)  # Farbe vom Rand (hellgrau-blau)
    py5.stroke_weight(1)  # Dicke vom Rand: 1 Pixel, also dünn
    py5.fill(*hinter)  # Füllfarbe innen (je nach Zustand weiss, grau, petrol oder orange)
    py5.rect(x, y, b, h, 6)                          # Rechteck mit runden Ecken (6)
    text(beschriftung, x + b / 2, y + h / 2, groesse, schrift, py5.CENTER,  # Text, Mitte vom Knopf, Grösse, Farbe, zentriert,
         gewaehlt or haupt, mitte=True)              # Beschriftung genau in die Mitte
    # Nur wenn es eine Aktion gibt und der Knopf aktiv ist: in die Klick-Liste eintragen
    if aktion and aktiv:  # nur dann:
        knoepfe.append((x, y, b, h, aktion))         # Knopf in die Liste für mouse_pressed()


# Unsichtbarer Knopf: nur klickbar, nichts wird gezeichnet
# (z.B ein Textfeld oder eine Zeile in der Klassenliste).
def flaeche(x, y, b, h, aktion):
    knoepfe.append((x, y, b, h, aktion))  # nur in die Klickliste eintragen, nichts zeichnen


# Helle Karte (Kasten) mit orangem Streifen oben
def karte(x, y, b, h, farbe=KARTE):
    py5.no_stroke()  # ohne Rand
    py5.fill(*farbe)  # Farbe der Karte
    py5.rect(x, y, b, h, 10)                         # Karte mit runden Ecken
    py5.fill(*AKZENT)  # Orange für den Streifen
    py5.rect(x, y, b, 5, 10, 10, 0, 0)               # 5 Pixel hoher Streifen, nur oben rund (je 10 oben)


# Kleines oranges Schild «Zusatz» an der Ecke eines Knopfs (bei den Parabeln).
def zusatz_marke(x, y):
    py5.no_stroke()  # ohne Rand
    py5.fill(*AKZENT)  # orange füllen
    py5.rect(x - 58, y - 10, 58, 20, 10)             # runde «Pille»
    text("Zusatz", x - 29, y, 12, WEISS, py5.CENTER, True, mitte=True)  # Wort «Zusatz» weiss in die Mitte


# Zeichnet ein kleines Schloss für gesperrte Stufen. (x | y) = unten in der Mitte vom Bügel
def schloss(x, y, farbe=GRAU):
    py5.no_fill()  # nicht füllen, nur Linien
    py5.stroke(*farbe)  # Linienfarbe
    py5.stroke_weight(2)  # Linien 2 Pixel dick
    py5.arc(x, y - 3, 10, 12, py5.PI, py5.TWO_PI)  # Bügel: halber Kreis oben
    py5.line(x - 5, y - 3, x - 5, y)  # linkes Bein vom Bügel
    py5.line(x + 5, y - 3, x + 5, y)  # rechtes Bein vom Bügel
    py5.no_stroke()  # ab jetzt ohne Rand
    py5.fill(*farbe)  # Füllfarbe
    py5.rect(x - 7, y, 14, 10, 2)  # Körper vom Schloss
    py5.stroke_weight(1)  # Liniendicke wieder normal


# Zeichnet ein Häkchen. (x | y) = Mitte, s = Grösse (1 = normal, 1.4 = grösser) # Dokumentliste (Mein Stand und Lehrperson) und Startseite bei der Hausaufgabe
def haken(x, y, farbe=WEISS, s=1):
    py5.no_fill()  # nicht füllen, nur Linien
    py5.stroke(*farbe)  # Farbe vom Häkchen
    py5.stroke_weight(2.5 * s)  # dicker, wenn das Häkchen grösser ist
    py5.line(x - 5 * s, y, x - 1.5 * s, y + 4 * s)  # kurzer Strich nach unten
    py5.line(x - 1.5 * s, y + 4 * s, x + 5.5 * s, y - 4 * s)  # langer Strich nach oben rechts
    py5.stroke_weight(1)  # Liniendicke wieder normal

# Zeichnet das Logo: Quadrat mit Achsen, Steigungsdreieck, Gerade und zwei Punkten.
# x, y = Ecke oben links, s = Grösse. Alle Masse sind Anteile von s (0.23 = 23 % von s).
# g = Bildschirm oder PDF-Seite
def logo(x, y, s, g=py5):
    g.no_stroke()  # ohne Rand
    g.fill(*PETROL)  # petrol füllen
    g.rect(x, y, s, s, s * 0.22)  # petrol Quadrat mit runden Ecken
    g.stroke(168, 214, 222)  # hellblau für die Achsen
    g.stroke_weight(s * 0.035)  # Liniendicke im Verhältnis zur Grösse
    g.line(x + s * 0.23, y + s * 0.18, x + s * 0.23, y + s * 0.77)  # y-Achse
    g.line(x + s * 0.23, y + s * 0.77, x + s * 0.83, y + s * 0.77)  # x-Achse
    g.stroke(205, 240, 245)  # fast weiss für den Rand vom Dreieck
    g.stroke_weight(s * 0.02)  # dünner Rand
    g.fill(64, 120, 130)  # dunkles Petrol für das Dreieck
    g.triangle(x + s * 0.3, y + s * 0.7, x + s * 0.6, y + s * 0.4, x + s * 0.6, y + s * 0.7)  # Steigungsdreieck
    g.stroke(*WEISS)  # weiss für die Gerade
    g.stroke_weight(s * 0.07)  # dicke Linie
    g.line(x + s * 0.25, y + s * 0.75, x + s * 0.78, y + s * 0.22)  # weisse Gerade
    g.no_stroke()  # ohne Rand
    g.fill(*ORANGE)  # orange füllen
    g.circle(x + s * 0.3, y + s * 0.7, s * 0.11)  # orange Punkte
    g.circle(x + s * 0.6, y + s * 0.4, s * 0.11)  # zweiter Punkt
    g.stroke_weight(1)  # Liniendicke wieder normal

# Kopfzeile mit Logo, Titel und, wenn gewünscht, einem Knopf rechts (z.B «Zurück»).
def kopfzeile(titel, knopf_text=None, ziel="menue"):
    # Balken über die ganze Breite des Bildschirms (auch über den Rand hinaus)
    py5.no_stroke()  # ohne Rand
    py5.fill(*KOPF)  # Farbe der Kopfzeile
    py5.rect(-rand_x / skala, -rand_y / skala, py5.width / skala, 64 + rand_y / skala)  # Balken zeichnen; durch skala teilen, weil alles vergrössert wird
    logo(36, 12, 40)  # Logo links
    text("Funktionsgraphen-Trainer", 88, 23, 20, WEISS, fett=True)  # Name des Programms
    text(titel, 370, 23, 15, HELLTEXT)  # Titel, z. B. «Mein Stand»
    if knopf_text:  # nur wenn ein Knopf gewünscht ist
        knopf(knopf_text, 1000, 14, 160, 36, lambda: gehe(ziel), haupt=knopf_text == "Abmelden")  # Knopf rechts, «Abmelden» ist orange
        #lambda: Aktion wird aufbewahrt und erst beim Klick ausgeführt


# Zeichnet das Koordinatensystem von −6 bis 6 mit Häuschen, Achsen und Zahlen.
def koordinatensystem(g=py5):
    g.stroke(*LINIE)  # Randfarbe
    g.stroke_weight(1)  # dünner Rand
    g.fill(*WEISS)  # weiss füllen
    g.rect(KS_X - 20, KS_Y - 20, KS_GROESSE + 40, KS_GROESSE + 40, 10)  # weisse Fläche
    g.stroke(214, 225, 238)  # helle Farbe für die Häuschen
    for i in range(-6, 7):                       # Häuschen i=-6,.....,6 (13 Linien)
        px, py = zu_pixel(i, i) # Pixelposition von Linie i also gleichzeitig die x-Pixel (senkrecht) und y-Pixel (waagrecht)
        g.line(px, KS_Y, px, KS_Y + KS_GROESSE)  # senkrechte Linie bei x = i
        g.line(KS_X, py, KS_X + KS_GROESSE, py)  # waagrechte Linie bei y = i
    g.stroke(*TINTE)  # dunkle Farbe für die Achsen
    g.stroke_weight(2) #Achsen dicker
    ox, oy = zu_pixel(0, 0)  # Pixel vom Ursprung (0 | 0)
    g.line(KS_X, oy, KS_X + KS_GROESSE, oy)      # x-Achse
    g.line(ox, KS_Y, ox, KS_Y + KS_GROESSE)      # y-Achse
    g.stroke_weight(1)  # Liniendicke wieder normal
    # Zahlen an den Achsen (ohne 0)
    for i in range(-5, 6): #Zaheln von -5 und 5
        if i != 0: # 0 wird weggelassen
            px, py = zu_pixel(i, i)  # Pixelposition für die Zahl i
            text(zahl(i), px, oy + 6, 12, GRAU, py5.CENTER, g=g)  # Zahlen unter der x-Achse
            text(zahl(i), ox - 16, py - 8, 12, GRAU, py5.CENTER, g=g)  # Zahlen links der y-Achse
    text("x", KS_X + KS_GROESSE - 16, oy - 24, 16, GRAU, g=g)  # Beschriftung x
    text("y", ox + 8, KS_Y + 2, 16, GRAU, g=g)  # Beschriftung y

# Graph von links nach rechts zeichnen; anteil < 1 ergibt die Animation
def kurve(f, farbe, anteil=1, g=py5):
    g.no_fill()  # Kurve nicht füllen
    g.stroke(*farbe)  # Linienfarbe
    g.stroke_weight(3)  # dicke Linie
    offen, x = False, -6  # offen = zeichne ich gerade eine Linie?; Start ganz links bei x = −6
    while x <= -6 + 12 * anteil:  # nach rechts; bei der Animation nur ein Teil (bei anteil < 1)
        y = wert(f, x)  # y zu diesem x ausrechnen
        if -6 <= y <= 6:  # nur zeichnen, wenn der Punkt im Bild liegt
            # neue Linie beginnen
            if not offen: #wenn gerade keine Linie läuft: neue Linie starten
                g.begin_shape()  # neue Linie beginnen
                offen = True  # merken: Linie ist offen
            g.vertex(*zu_pixel(x, y))  # Punkt an die Linie anhängen
        elif offen:  # Punkt ausserhalb: Linie beenden
            g.end_shape()  # Linie abschliessen
            offen = False  # merken: keine Linie offen
        x += 0.02  # kleiner Schritt nach rechts, so wird die Kurve glatt
    if offen: #am Ende noch eine offene Linie? Beenden
        g.end_shape()  # Linie abschliessen
    g.stroke_weight(1)  # Liniendicke wieder normal


# Farbiger Punkt bei (x | y), groesse = Durchmesser in Pixel
def punkt(x, y, farbe, groesse=12, g=py5):
    g.no_stroke()  # ohne Rand
    g.fill(*farbe)  # Farbe vom Punkt
    g.circle(*zu_pixel(x, y), groesse) # Kreis an der richtigen Pixelstelle

# Steigungsdreieck: 1 nach rechts, dann «hoehe» nach oben
def dreieck(x, y, hoehe, g=py5):
    g.stroke(*VIOLETT)  # violetter Rand
    g.stroke_weight(3)  # dicker Rand
    g.fill(*VIOLETT, 45)  # gleiche Farbe, aber durchsichtig (45)
    g.triangle(*zu_pixel(x, y), *zu_pixel(x + 1, y), *zu_pixel(x + 1, y + hoehe))  # Ecken: Start, 1 nach rechts, dann hoehe nach oben
    g.stroke_weight(1) # Idee: nächste Sache, zum Beispiel die Knöpfe rechts, wieder dünne Ränder haben

# Gut lesbare Beschriftung im Koordinatensystem: weisser Kasten, farbige SchriftElias
def schild(t, px, py, farbe, g=py5):
    g.text_font(FETT, 17)  # fette Schrift, Grösse 17
    b = g.text_width(t) + 18  # Breite vom Kasten = Textbreite + etwas Rand
    g.stroke(*farbe)  # Rand in der Farbe vom Text
    g.stroke_weight(2)  # Rand 2 Pixel
    g.fill(*WEISS)  # innen weiss
    g.rect(px - b / 2, py - 15, b, 30, 6)  # Kasten um den Text
    text(t, px, py, 17, farbe, py5.CENTER, True, g, mitte=True)  # Text genau in die Mitte
    g.stroke_weight(1)  # Liniendicke wieder normal

# Zeichnet eine Karte: Lösung des Kindes orange, nach dem Prüfen den richtigen Graphen blau
def karte_zeichnen(a, vergleich, anteil=1, g=py5):
    f = a["f"]                                   # die richtige Funktion der Aufgabe
    # --- Fall 1: Gleichung ablesen ---
    if a["art"] == "ablesen":  # Gleichung ablesen?
        kurve(f, BLAU, 1, g)                     # der vorgegebene Graph ist immer blau zu sehen
        if vergleich:                            # nach dem Prüfen:
            kurve(dict(f, **a["wahl"]), ORANGE, anteil, g)   # Graph zur Gleichung, die das Kind eingestellt hat, in Orange darüber
        return                                   # fertig, der Rest gilt nur für «Graph zeichnen»

    # --- Fall 2: Graph zeichnen ---
    # Alle Punkte des Kindes in eine Liste sammeln
    liste = [tuple(p) for p in a["punkte"]]      # die 3 Wertepaare
    if a["punkt_q"]:                             # falls gesetzt: der besondere Punkt
        liste.append(tuple(a["punkt_q"]))  # als Paar (x, y) anhängen
    if a["nullstelle"] is not None:              # falls gesetzt: die Nullstelle (y ist dort 0)
        liste.append((a["nullstelle"], 0))  # Nullstelle als Punkt (x | 0) anhängen
    liste = sorted(set(liste))                   # doppelte weg, von links nach rechts sortieren

    # Die Punkte orange verbinden
    g.no_fill()  # nicht füllen
    g.stroke(*ORANGE)  # orange Linie
    g.stroke_weight(3)                           # dicke Linie
    if f["typ"] == "parabel" and len(liste) > 2:  # Parabel mit mehr als 2 Punkten?
        g.begin_shape()                          # Parabel: weiche Kurve durch alle Punkte
        for p in [liste[0]] + liste + [liste[-1]]:   # Anfang und Ende doppelt, sonst fehlt
            g.curve_vertex(*zu_pixel(*p))        # das erste und letzte Stück der Kurve
        g.end_shape()  # Kurve abschliessen
    else:  # sonst (Gerade oder zu wenig Punkte):
        for p1, p2 in zip(liste, liste[1:]):     # Gerade: Punkt 1 mit 2, 2 mit 3 usw.
            g.line(*zu_pixel(*p1), *zu_pixel(*p2))   # mit geraden Linien verbinden (wie ein Lineal)
    g.stroke_weight(1)                           # Liniendicke zurück

    if vergleich:                                # nach dem Prüfen:
        kurve(f, BLAU, anteil, g)                # richtiger Graph blau darüber (wächst bei anteil < 1)

    # Punkte zuletzt zeichnen, damit sie über den Linien liegen
    for x, y in a["punkte"]:  # jedes Wertepaar
        punkt(x, y, ORANGE, 12, g)               # Wertepaare: orange
    if a["punkt_q"]:  # besonderer Punkt gesetzt?
        punkt(*a["punkt_q"], GRUEN, 16, g)       # besonderer Punkt: grün und etwas grösser
    if a["nullstelle"] is not None:  # Nullstelle gesetzt?
        punkt(a["nullstelle"], 0, ROT, 16, g)    # Nullstelle: rot

# --- 5. Aufgaben erstellen und bewerten --------------------------------------
# [KI] Code: Claude. Unser Prompt (sinngemäss):
#   «Teilschritte: zuerst besonderer Punkt, dann Wertepaare, dann Nullstelle. Punkte
#    pro Teilschritt, Tipps kosten Punkte und passen zur Aufgabe. Keine doppelten
#    Aufgaben, Prüfungen gemischt, Parabeln nur ablesen, Lerntipp je nach Fehler.»
#   Unsere Vorgaben: didaktischer Ablauf in Teilschritten, Bewertung, Tipp-Konzept,
#   Mathematik geprüft.
def neue_aufgabe():
    s = einst["stufe"]  # gewählte Stufe
    schon_da = [k["f"] for k in karten] + ([aufgabe["f"]] if aufgabe else [])  # Funktionen, die in dieser Serie schon vorkamen (damit nichts doppelt kommt)
    for versuch in range(100):  # höchstens 100 Versuche für eine passende Aufgabe
        if s == 1:  # Stufe 1: proportional, q = 0
            f = {"typ": "prop", "m": random.choice([-3, -2, -1, -0.5, 0.5, 1, 2, 3]), "q": 0}  # zufälliges m, q = 0
        elif s == 2:  # Stufe 2: ganze Zahlen
            f = {"typ": "gerade", "m": random.choice([-3, -2, -1, 1, 2, 3]),  # zufälliges m ...
                 "q": random.choice([-4, -3, -2, -1, 1, 2, 3, 4])}  # ... und zufälliges q
        elif s == 3:  # Stufe 3: auch Kommazahlen
            f = {"typ": "gerade", "m": random.choice([-2.5, -2, -1.5, -0.5, 0.5, 1.5, 2, 2.5]),  # m mit Kommazahlen ...
                 "q": random.choice([-3.5, -2.5, -1.5, -1, 1, 1.5, 2.5, 3.5])}  # ... und q mit Kommazahlen
        else:  # Stufe 4: Parabel mit ganzen Nullstellen
            a, k = random.choice([-1, 1]), random.choice([1, 2])  # a = −1 oder 1, k = Abstand der Nullstellen vom Scheitel
            f = {"typ": "parabel", "a": a, "d": random.randint(-2, 2), "e": -a * k * k}  # e so wählen, dass die Nullstellen ganze Zahlen sind
        # Nullstelle muss im Bild liegen, und keine Aufgabe soll doppelt vorkommen
        if all(abs(n) <= 5 for n in nullstellen(f)) and f not in schon_da: # höchstens 5 von der Mitte entfernt und noch nicht dagewesen
            break # passt: Schleife verlassen
    art = einst["richtung"]  # zeichnen, ablesen oder gemischt
    if art == "gemischt":  # gemischt gewählt?
        art = random.choice(["zeichnen", "ablesen"])  # bei gemischt zufällig wählen
    if f["typ"] == "parabel":                            # Parabeln: nur Gleichung ablesen
        art = "ablesen"  # Parabel immer ablesen
    wahl = {name: (1 if name in "ma" else 0) for name, _, _ in PARAMETER[f["typ"]]}  # Startwerte zum Ablesen: m und a = 1, sonst 0
    # die Karte als Wörterbuch: Aufgabe, Eingaben der Kinder, Tipps, Zeit, Ergebnis
    return {"f": f, "art": art, "schritt": 1, "punkt_q": None, "punkte": [], # Es passiert also jedes Mal, wenn eine neue Karte gebraucht wird
            "nullstelle": None, "wahl": wahl, "tipps": 0, "geprueft": False,  # Nullstelle, eingestellte Werte, Tipps, geprüft?
            "dreieck": [], "dreieck_an": False,  # Steigungsdreieck zum selbst Zeichnen
            "start": py5.millis(), "zeit": 0, "ergebnis": None}  # Startzeit, Zeit, Ergebnis


# Gilt als richtig, wenn es höchstens 0,3 daneben liegt (Klicks sind nie ganz genau).
def nahe(a, b):
    return abs(a - b) <= 0.3  # Abstand höchstens 0,3?

# Gibt (Punkte, Zeilen, Lerntipp) zurück. Höchstens 4 Punkte pro Karte.
def bewerten(a):
    f = a["f"]  # richtige Funktion
    punkte, zeilen, fehler = 0, [], []  # Startwerte: 0 Punkte, keine Textzeilen, keine Fehler
    if a["art"] == "zeichnen":  # Graph zeichnen:
        bx, by, name = besonderer_punkt(f)  # welcher Punkt richtig wäre
        p = a["punkt_q"]  # angeklickter besonderer Punkt
        if p and nahe(p[0], bx) and nahe(p[1], by):  # angeklickter Punkt nahe genug?
            punkte += 1  # 1 Punkt dazu
            zeilen.append(name + " richtig (1 P)")  # Zeile für die Rückmeldung
        else:  # sonst: falsch
            zeilen.append(f"{name} falsch, richtig: ({zahl(bx)} | {zahl(by)})")  # Zeile mit der richtigen Lösung
            fehler.append({"prop": "x1", "gerade": "q", "parabel": "scheitel"}[f["typ"]])  # Fehler merken für den Lerntipp
        gut = sum(1 for x, y in a["punkte"] if nahe(y, wert(f, x)))  # wie viele Wertepaare liegen auf dem Graphen?
        punkte += PUNKTE_WERTEPAARE[gut]  # 0 bis 2 Punkte, siehe PUNKTE_WERTEPAARE
        zeilen.append(f"{gut} von {WERTEPAARE} Wertepaaren richtig "  # Zeile mit der Anzahl richtiger Wertepaare
                      f"({zahl(PUNKTE_WERTEPAARE[gut])} P)")  # Fortsetzung
        if gut < WERTEPAARE:  # nicht alle richtig?
            fehler.append("wertepaare")  # Fehler merken
        n = a["nullstelle"]  # angeklickte Nullstelle
        if n is not None and any(nahe(n, z) for z in nullstellen(f)):  # liegt die Nullstelle nahe einer richtigen?
            punkte += 1  # 1 Punkt dazu
            zeilen.append("Nullstelle richtig (1 P)")  # Zeile für die Rückmeldung
        else:  # sonst: falsch
            zeilen.append("Nullstelle falsch, richtig: x = "  # Zeile mit der richtigen Nullstelle
                          + " oder ".join(zahl(z) for z in nullstellen(f)))  # mehrere Nullstellen mit «oder» verbinden
            fehler.append("nullstelle")  # Fehler merken
    else:  # Gleichung ablesen:
        for name, _, max_p in PARAMETER[f["typ"]]:  # jeden Wert einzeln prüfen (m, q oder a, d, e)
            gewaehlt, richtig = a["wahl"][name], f[name]  # eingestellter Wert und richtiger Wert
            if gewaehlt == richtig:  # gleich?
                punkte += max_p  # volle Punkte für diesen Wert
                zeilen.append(f"{name} richtig ({zahl(max_p)} P)")  # Zeile für die Rückmeldung
            else:  # sonst: falsch
                zeilen.append(f"{name} falsch, richtig: {name} = {zahl(richtig)}")  # Zeile mit der richtigen Lösung
                if gewaehlt == -richtig and name == "m":  # nur das Vorzeichen falsch?
                    fehler.append("vorzeichen")  # Fehler: Vorzeichen
                else:  # sonst:
                    fehler.append("scheitel" if name in "de" else name)  # d und e sind der Scheitel, sonst der Name (m, q oder a)
    # jeder Tipp kostet 0,5 Punkte (nie weniger als 0)
    if a["tipps"]:  # wurden Tipps genommen?
        punkte = max(0, punkte - a["tipps"] * 0.5)  # pro Tipp 0,5 abziehen, aber nicht unter 0
        zeilen.append(f"{a['tipps']} Tipp(s): −{zahl(a['tipps'] * 0.5)} P")  # Zeile für die Rückmeldung
    punkte = math.floor(punkte * 2 + 1e-9) / 2             # auf halbe Punkte abrunden
    return punkte, zeilen, (fehler[0] if fehler else None)  # Punkte, Texte für die Rückmeldung, erster Fehler für den Lerntipp


# Wird beim Klick auf «Prüfen» oder «Abgeben» ausgeführt.
def pruefen():
    a = aufgabe  # kurzer Name für die aktuelle Karte
    a["geprueft"], a["zeit"] = True, (py5.millis() - a["start"]) / 1000  # geprüft, Zeit in Sekunden
    a["ergebnis"], a["gezeigt_ab"] = bewerten(a), py5.millis()  # bewerten, Startzeit für die Animation
    karten.append(a)  # Karte zur Serie hinzufügen
    if einst["modus"] == "pruefung":  # in der Prüfung ohne Rückmeldung direkt weiter
        naechste_karte()  # nächste Karte


# Nächste Karte zeigen oder, wenn alle gelöst sind, die Serie beenden.
def naechste_karte():
    global aufgabe, nummer, bildschirm  # diese Variablen ausserhalb der Funktion ändern
    if nummer >= einst["anzahl"]:  # schon alle Karten gelöst?
        serie_beenden()  # Serie beenden
    else:  # sonst:
        nummer += 1  # sonst nächste Nummer (Zähler hochzählen)
        aufgabe, bildschirm = neue_aufgabe(), "aufgabe"  # neue Aufgabe zeigen


# Neue Serie beginnen (Klick auf «Start» oder «Nochmals»).
def serie_starten():
    global karten, nummer, theorie_gesehen  # diese Variablen ausserhalb der Funktion ändern
    if not theorie_gesehen:                     # beim ersten Mal zuerst die Theorie
        theorie_gesehen = True  # merken: Theorie gesehen
        theorie_oeffnen(0, "start")  # Theorie Bedienung öffnen, danach geht es los
        return  # hier aufhören
    karten, nummer = [], 0  # leere Liste, Zähler auf 0
    naechste_karte()  # erste Karte zeigen


# Serie fertig: speichern und Auswertung zeigen.
def serie_beenden():
    global letzte_serie, bildschirm, ha_laeuft  # diese Variablen ausserhalb der Funktion ändern
    letzte_serie = {"name": schueler, "datum": datetime.now().isoformat(timespec="seconds"),  # alles Wichtige zur Serie
                    "modus": einst["modus"], "stufe": einst["stufe"],  # Modus und Stufe
                    "richtung": einst["richtung"], "karten": karten,  # Richtung und alle Karten
                    "hausaufgabe": ha_laeuft}  # Kennung der Hausaufgabe oder None
    lernstand.append(letzte_serie)  # zum Lernstand hinzufügen
    speichern(LERNSTAND, lernstand)  # in die Datei schreiben
    ha_laeuft, bildschirm = None, "auswertung"  # Hausaufgabe ist vorbei, Auswertung zeigen


# Gleichung ablesen: Wert mit − oder + eine Stufe ändern (schritt = −1 oder +1).
def wert_aendern(a, name, werte, schritt):
    i = werte.index(a["wahl"][name]) + schritt  # Platz in der Liste der möglichen Werte, eins weiter
    a["wahl"][name] = werte[max(0, min(len(werte) - 1, i))]  # nicht über den Anfang oder das Ende hinaus


# Ein Kind startet die Hausaufgabe: Einstellungen der Lehrperson übernehmen, läuft als Prüfung.
def ha_starten():
    global ha_laeuft  # Variable ausserhalb der Funktion ändern
    einst.update(modus="pruefung", stufe=hausaufgabe["stufe"],  # Einstellungen der Hausaufgabe übernehmen, immer als Prüfung
                 richtung=hausaufgabe["richtung"], anzahl=hausaufgabe["anzahl"])  # Fortsetzung
    ha_laeuft = hausaufgabe["datum"]  # merken, dass es die Hausaufgabe ist
    serie_starten()  # Serie starten


# Die Lehrperson erteilt eine Hausaufgabe, sie wird in hausaufgabe.json gespeichert.
def ha_erteilen():
    global hausaufgabe  # Variable ausserhalb der Funktion ändern
    hausaufgabe = dict(ha_entwurf, datum=datetime.now().isoformat(timespec="seconds"))  # Einstellungen + Datum (das Datum ist die Kennung)
    speichern(HAUSAUFGABE, hausaufgabe)  # in die Datei schreiben
    zeige_hinweis("Hausaufgabe erteilt. Die Klasse sieht sie auf der Startseite.")  # Meldung unten anzeigen


# Die Lehrperson beendet die Hausaufgabe.
def ha_beenden():
    global hausaufgabe  # Variable ausserhalb der Funktion ändern
    hausaufgabe = None  # keine Hausaufgabe mehr
    speichern(HAUSAUFGABE, None)  # auch in der Datei löschen
    zeige_hinweis("Hausaufgabe beendet.")  # Meldung unten anzeigen


# --- 6. Theorie --------------------------------------------------------------
# [KI] Code: Claude. Unser Prompt (sinngemäss):
#   «Theorie zu Beginn und wieder aufrufbar, farbiger mit Bildern, Buchstaben
#    farbig (m violett, q grün wie in den Aufgaben).»
#   Unsere Vorgaben: Theorie-Inhalte fachlich geprüft, gleiche Farben wie in den Aufgaben.
THEORIE = [  # Liste der 4 Theorieseiten
    {"tab": "Bedienung", "titel": "So funktioniert der Trainer", #Name auf dem Reiter und Überschrift rechts (darunter)
     "f": {"typ": "gerade", "m": 0.5, "q": -1}, "formel": None, # Beispielfunktion, die links als Graph gezeichnet wird und None (keine allg. Formel)
     "marken": [("punkt", -4, -3, ORANGE, "2", 0, 34), ("punkt", -2, -2, ORANGE, "2", 0, 34),  # Markierungen im Bild: 3 orange Wertepaare ...
                ("punkt", 4, 1, ORANGE, "2", 0, -34), ("punkt", 0, -1, GRUEN, "1", 32, 24),  # ... und der grüne Punkt q
                ("punkt", 2, 0, ROT, "3", 0, -36)],  # rote Nullstelle
     "bloecke": [(GRUEN, "1", "Besonderen Punkt setzen",#Erklär Blöcke (Farbe, Zeichen im Kreis, Überschrift und Text)
                  "Zum Beispiel den y-Achsenabschnitt anklicken, dann «Weiter»."),  # Text zum Block 1
                 (ORANGE, "2", "Drei Wertepaare setzen",  # Block 2
                  "Punkte ausrechnen und anklicken. Alle Punkte werden automatisch verbunden."),  # Text zum Block 2
                 (ROT, "3", "Nullstelle markieren",  # Block 3
                  "Auf die x-Achse klicken, wo der Graph sie schneidet. Dann «Prüfen». "  # Text zum Block 3
                  "Ein Tipp zeigt dir im Bild, wo es weitergeht."),  # Fortsetzung
                 (BLAU, "±", "Gleichung ablesen",  # Block 4
                  "Werte mit − und + einstellen. Das Steigungsdreieck kannst du selbst "  # Text zum Block 4
                  "einzeichnen. Jeder Tipp kostet 0,5 Punkte.")]},  # Fortsetzung, Ende der Seite
    {"tab": "Proportional", "titel": "Proportionale Funktion",  # Seite 2: Proportional
     "f": {"typ": "prop", "m": 2, "q": 0}, "formel": "prop",  # Beispiel y = 2x und allgemeine Formel
     "marken": [("dreieck", 0, 0, 2, "m = 2"), ("punkt", 0, 0, GRUEN, "(0 | 0)", -60, 36),  # Steigungsdreieck und Ursprung
                ("punkt", 2, 4, ORANGE, "(2 | 4)", 54, 0)],  # Wertepaar (2 | 4)
     "bloecke": [(GRUEN, "0", "Durch den Ursprung",  # Block 1
                  "Der Graph ist eine Gerade durch den Punkt (0 | 0)."),  # Text
                 (VIOLETT, "m", "Steigung m",  # Block 2
                  "1 nach rechts, dann m nach oben. Bei x = 1 ist y = m. Im Bild ist m = 2."),  # Text
                 (ORANGE, "x", "Wertepaare",  # Block 3
                  "x einsetzen, y ausrechnen: x = 2 ergibt y = 2 · 2 = 4."),  # Text
                 (BLAU, "×", "Proportional heisst",  # Block 4
                  "Doppeltes x ergibt doppeltes y, dreifaches x dreifaches y.")]},  # Text, Ende der Seite
    {"tab": "Linear", "titel": "Lineare Funktion",  # Seite 3: Linear
     "f": {"typ": "gerade", "m": 2, "q": 1}, "formel": "gerade",  # Beispiel y = 2x + 1
     "marken": [("dreieck", 0, 1, 2, "m = 2"), ("punkt", 0, 1, GRUEN, "q = 1", -52, 0),  # Steigungsdreieck und q
                ("punkt", -0.5, 0, ROT, "N", -40, 26), ("punkt", 2, 5, ORANGE, "(2 | 5)", 54, 0)],  # Nullstelle und Wertepaar
     "bloecke": [(GRUEN, "q", "y-Achsenabschnitt q",  # Block 1
                  "Hier schneidet die Gerade die y-Achse, im Punkt (0 | q). Im Bild ist q = 1."),  # Text
                 (VIOLETT, "m", "Steigung m",  # Block 2
                  "1 nach rechts, dann m nach oben. Ist m negativ, geht es nach unten."),  # Text
                 (ROT, "N", "Nullstelle",  # Block 3
                  "Dort ist y = 0. Aus 0 = 2x + 1 folgt x = −0,5."),  # Text
                 (ORANGE, "x", "Wertepaare",  # Block 4
                  "x einsetzen, y ausrechnen: x = 2 ergibt y = 2 · 2 + 1 = 5.")]},  # Text, Ende der Seite
    {"tab": "Parabel", "titel": "Zusatz: Einfache Parabel",  # Seite 4: Parabel (Zusatz)
     "f": {"typ": "parabel", "a": 1, "d": 1, "e": -4}, "formel": "parabel",  # Beispiel y = (x − 1)² − 4
     "marken": [("dreieck", 1, -4, 1, "a = 1"), ("punkt", 1, -4, GRUEN, "S (1 | −4)", -76, 0),  # Dreieck und Scheitel
                ("punkt", -1, 0, ROT, "N", -28, -26), ("punkt", 3, 0, ROT, "N", 28, -26),  # zwei Nullstellen
                ("punkt", 4, 5, ORANGE, "(4 | 5)", -56, 0)],  # Wertepaar
     "bloecke": [(GRUEN, "S", "Scheitelpunkt S(d | e)",  # Block 1
                  "Der tiefste oder höchste Punkt. Bei (x − 1)² ist d = 1, bei (x + 1)² ist d = −1."),  # Text
                 (VIOLETT, "a", "Öffnung a",  # Block 2
                  "a = 1: nach oben offen, a = −1: nach unten offen."),  # Text
                 (ROT, "N", "Nullstellen",  # Block 3
                  "Eine Parabel kann zwei Nullstellen haben. Im Bild x = −1 und x = 3."),  # Text
                 (ORANGE, "x", "Wertepaare",  # Block 4
                  "x = 4 ergibt y = (4 − 1)² − 4 = 5.")]},  # Text, Ende der Seite
]  # Ende der Liste

# Theorie öffnen. nr = Reiter (0 Bedienung, 1 Proportional, 2 Linear, 3 Parabel),
# nach = wohin «Zurück» führt (ohne Angabe: zum aktuellen Bildschirm).
def theorie_oeffnen(nr, nach=None):
    global theorie_seite, zurueck_zu, bildschirm #Theorie-Seite: welcher Reiter und Zurück zu: wohin zurück? und leer = akuteller Bildschirm
    theorie_seite, zurueck_zu, bildschirm = nr, nach or bildschirm, "theorie"  # neue Werte setzen; nach or bildschirm = ohne Angabe der aktuelle Bildschirm


# Theorie schliessen. Beim ersten Start geht es danach direkt mit den Aufgaben los.
def theorie_schliessen():
    if zurueck_zu == "start":  # erster Start?
        serie_starten()  # dann direkt Aufgaben
    else:  # sonst:
        gehe(zurueck_zu)  # zurück, woher man kam


# Anderen Reiter in der Theorie wählen.
def theorie_tab(nr):
    global theorie_seite  # Variable ausserhalb der Funktion ändern
    theorie_seite = nr  # neuen Reiter merken


# Zeichnet eine Markierung der Theorie ins Koordinatensystem (siehe Liste THEORIE oben).
def marke(m):
    if m[0] == "dreieck":                    # ist es ein Dreieck?
        _, x, y, hoehe, t = m                # Angaben auspacken; _ = das Wort «dreieck», wird nicht gebraucht (Steigungsdreieck zeichnen)
        dreieck(x, y, hoehe)                 # violettes Steigungsdreieck: ab (x | y) 1 nach rechts, hoehe nach oben
        px, py = zu_pixel(x + 0.5, y)        # Mitte der waagrechten Seite (in Pixel)
        schild("1", px, py + (22 if hoehe > 0 else -22), VIOLETT)  # Schild «1»
                                             # Schild «1» unter die waagrechte Seite
                                             # (geht das Dreieck nach unten, dann darüber)
        px, py = zu_pixel(x + 1, y + hoehe / 2)   # Mitte der senkrechten Seite
        schild(t, px + 48, py, VIOLETT)      # Schild z. B. «m = 2» rechts daneben
    else:                                    # sonst ist es ein Punkt
        _, x, y, farbe, t, dx, dy = m        # Angaben auspacken: Lage, Farbe, Text, Verschiebung
        punkt(x, y, farbe, 16)               # farbigen Punkt zeichnen
        if t:                                # nur wenn es einen Text gibt:
            px, py = zu_pixel(x, y)          # Lage des Punkts in Pixel
            schild(t, px + dx, py + dy, farbe)   # Schild um dx, dy verschoben,
                                             # damit es den Punkt nicht verdeckt

# Gleichung oben links im Koordinatensystem (nur in der Theorie).
def gleichungskasten(f):
    py5.text_font(FETT, 22)                                          # fette Schrift, Grösse 22
    b = sum(py5.text_width(t) for t, _ in gleichung_teile(f)) + 28  # Breite vom Kasten = Textbreite + Rand
    py5.stroke(*BLAU)                                                # Randfarbe blau, passend zum Graphen
    py5.stroke_weight(2)                                             # Rand 2 Pixel dick
    py5.fill(*WEISS)                                                 # innen weiss
    py5.rect(KS_X + 10, KS_Y + 10, b, 42, 6)                         # Kasten zeichnen
    bunter_text(gleichung_teile(f), KS_X + 24, KS_Y + 19, 22, fett=True)  # Gleichung farbig hineinschreiben

# --- 7. Bildschirme ----------------------------------------------------------
# [KI] Code: Claude. Unser Prompt (sinngemäss):
#   «Startansicht ändern, Steigungsdreieck selbst zeichnen, Rückmeldung mit
#    allgemeiner Formel. Mein Stand mit Wochenübersicht (Zeit nur bei Prüfungen).
#    Lehrperson sieht den Stand der Klasse.»
#   Unsere Vorgaben: Inhalt jeder Seite, Wochenübersicht, Sicht der Lehrperson.
# Anmeldeseite mit zwei Textfeldern.
def zeichne_login():
    karte(380, 80, 440, 560)  # grosse helle Karte in der Mitte # x=380 von links, y=80 von oben, 440 breit, 560 hoch
    logo(556, 110, 88)  # Logo darüber # Ecke oben links bei x=556, y=110, Grösse 88 × 88
    text("Funktionsgraphen-Trainer", 600, 212, 26, PETROL, py5.CENTER, True)  # Programmname zentriert
    for feld, y in (("name", 270), ("passwort", 360)):  # zwei Felder: Name und Passwort
        aktiv = aktives_feld == feld  # wird gerade in dieses Feld getippt?
        text("Vorname" if feld == "name" else "Passwort", 420, y, 15)  # Beschriftung über dem Feld
        py5.stroke(*(AKZENT if aktiv else LINIE))  # aktives Feld mit orangem Rand
        py5.stroke_weight(2 if aktiv else 1)  # Randdicke: 2 Pixel im aktiven Feld, sonst 1
        py5.fill(*WEISS)  # Feld innen weiss
        py5.rect(420, y + 24, 360, 46, 6)  # Feld: x=420, y+24, 360 breit, 46 hoch, Ecken rund (6)
        inhalt = eingabe[feld] if feld == "name" else "•" * len(eingabe[feld])  # Passwort als Punkte anzeigen
        strich = "|" if aktiv and py5.millis() // 500 % 2 else ""  # blinkender Strich im aktiven Feld
        text(inhalt + strich, 434, y + 36, 18)  # Eingabe und blinkenden Strich hineinschreiben, Schriftgrösse 18
        flaeche(420, y + 24, 360, 46, lambda feld=feld: feld_waehlen(feld))  # Klick ins Feld wählt es aus
    knopf("Anmelden", 420, 470, 360, 50, anmelden, haupt=True)  # oranger Knopf Anmelden
    knopf("Beenden", 420, 534, 360, 40, py5.exit_sketch)  # Knopf Beenden schliesst das Programm
    text(meldung, 600, 592, 15, ROT, py5.CENTER)  # Fehlermeldung, z. B. Passwort falsch


# Grosse Kachel auf der Startseite (Üben, Prüfung, Theorie, Mein Stand).
def kachel(x, y, b, h, titel, info, aktion):  # Position, Grösse, Titel, Text und Aktion beim Klick
    darueber = maus_ueber(x, y, b, h)  # True, wenn die Maus auf der Kachel ist
    if darueber:                                     # leichter Schatten statt Rand
        py5.no_stroke()  # ohne Rand
        py5.fill(0, 0, 0, 45)  # Schwarz, fast durchsichtig (45 von 255)
        py5.rect(x + 2, y + 6, b, h, 10)  # etwas nach unten verschoben: wirkt wie ein Schatten
    karte(x, y, b, h, WEISS if darueber else KARTE)  # Kachel selbst: weiss mit Maus darauf, sonst hellgrau
    text(titel, x + 28, y + 30, 28, PETROL, fett=True)  # Titel gross, fett, petrol
    absatz(info, x + 28, y + 80, b - 56, 60, 16, TINTE)  # Beschreibung mit Zeilenumbruch
    flaeche(x, y, b, h, aktion)  # die ganze Kachel ist klickbar


# Startseite der Schüler und Schülerinnen
def zeichne_menue():
    kopfzeile("Angemeldet: " + schueler, "Abmelden", "login")  # Kopfzeile mit Name und Knopf Abmelden
    text("Hallo " + schueler + "!", 60, 92, 36, AKZENT, fett=True)  # Begrüssung in Orange
    text("Was möchtest du heute machen?", 60, 142, 18, WEISS)  # Frage darunter
    kacheln = [("Üben", "Nach jeder Karte siehst du sofort, was richtig ist.",  # die vier Kacheln: Titel, Text, Aktion
                lambda: einstellen("ueben")),  # Klick: Üben einstellen
               ("Prüfung", "Die Rückmeldung kommt erst am Schluss. Die Zeit läuft mit.",  # Kachel Prüfung
                lambda: einstellen("pruefung")),  # Klick: Prüfung einstellen
               ("Theorie", "Formeln, Beispiele und Bilder zum Nachschauen.",  # Kachel Theorie
                lambda: theorie_oeffnen(2)),  # Klick: Theorie Linear öffnen
               ("Mein Stand", "Wochenübersicht und deine Resultate als PDF.",  # Kachel Mein Stand
                lambda: gehe("stand"))]  # Klick: Mein Stand zeigen
    for i, (titel, info, aktion) in enumerate(kacheln):  # jede Kachel mit Nummer i
        kachel(60 + i % 2 * 550, 190 + i // 2 * 170, 530, 150, titel, info, aktion)  # 2 × 2 Raster: i % 2 = Spalte, i // 2 = Zeile
    if hausaufgabe:  # nur wenn es eine Hausaufgabe gibt
        karte(60, 540, 1080, 110)  # breite Karte unten
        text("Hausaufgabe", 88, 562, 22, PETROL, fett=True)  # Überschrift
        text(ha_text(hausaufgabe), 88, 598, 16, TINTE)  # Beschreibung der Hausaufgabe
        text("Läuft als Prüfung mit Zeit.", 88, 622, 14, GRAU)  # Hinweis in Grau
        if ha_erledigt(schueler):  # schon gemacht: grünes Häkchen
            py5.no_stroke()  # ohne Rand
            py5.fill(*GRUEN)  # grün füllen
            py5.circle(940, 595, 34)  # grüner Kreis
            haken(940, 595, WEISS, 1.4)  # weisses Häkchen darin
            text("erledigt", 970, 595, 18, GRUEN, fett=True, mitte=True)  # Wort «erledigt» daneben
        else:  # sonst:
            knopf("Hausaufgabe starten", 880, 568, 230, 54, ha_starten, haupt=True)  # sonst Knopf zum Starten


# Klick auf «Üben» oder «Prüfung»: Modus merken und Einstellungen zeigen.
def einstellen(modus):
    global ha_laeuft  # Variable ausserhalb der Funktion ändern
    einst["modus"], ha_laeuft = modus, None  # Modus merken, keine Hausaufgabe
    gehe("einstellungen")  # Einstellungen zeigen


def einstellungs_knoepfe(d, sperre, nur_gemischt):  # d = Einstellungen, sperre = Stufen sperren?, nur_gemischt = nur Gemischt?
    """Thema, Richtung und Anzahl wählen (für Üben, Prüfung und Hausaufgabe)."""
    text("Thema", 60, 104, 22, fett=True)  # Überschrift links
    gesperrt = [i for i in STUFEN if sperre and not stufe_frei(i)]  # gesperrte Stufen (nur bei Kindern, nicht bei der Lehrperson)
    if d["stufe"] in gesperrt:  # ist die gewählte Stufe gesperrt?
        d["stufe"] = 1  # eine gesperrte Stufe darf nicht gewählt bleiben
    for i in STUFEN:  # für jede Stufe
        y = 76 + i * 64  # Höhe dieses Knopfs
        knopf(f"{i}   {STUFEN[i]}", 60, y, 560, 52, lambda i=i: d.update(stufe=i),  # ein Knopf pro Stufe, gesperrt = grau
              d["stufe"] == i, i not in gesperrt)  # gewählt? und aktiv, wenn nicht gesperrt
        if i in gesperrt:  # gesperrt?
            schloss(80, y + 24)  # Schloss links auf den Knopf
    zusatz_marke(612, 332)  # Schild «Zusatz» bei Stufe 4
    if gesperrt:  # gibt es gesperrte Stufen?
        absatz(frei_text(gesperrt[0]), 64, 390, 556, 34, 13, GRAU)  # Hinweis zur nächsten gesperrten Stufe
    text("Richtung", 680, 104, 22, fett=True)  # Überschrift rechts
    if nur_gemischt:  # Prüfung und Hausaufgabe: immer gemischt
        d["richtung"] = "gemischt"  # Richtung auf gemischt setzen
        text("Prüfungen sind immer gemischt.", 680, 340, 15, GRAU)  # Hinweis
    if d["stufe"] == 4:  # Stufe 4 gewählt?
        text("Bei Parabeln gibt es nur «Gleichung ablesen».", 680, 364, 15, GRAU)  # Hinweis für Parabeln
    for i, w in enumerate(RICHTUNG):  # für jede Richtung ein Knopf
        knopf(RICHTUNG[w], 680, 140 + i * 64, 460, 52, lambda w=w: d.update(richtung=w),  # Knopf: Text, Lage, Klick setzt die Richtung
              d["richtung"] == w, not nur_gemischt or w == "gemischt")  # bei Prüfungen nur «Gemischt» klickbar
    text("Anzahl Karten", 60, 424, 22, fett=True)  # Überschrift unten
    for i, n in enumerate((5, 10, 15)):  # drei Knöpfe: 5, 10 oder 15 Karten
        knopf(str(n), 60 + i * 120, 460, 100, 52, lambda n=n: d.update(anzahl=n),  # Klick setzt die Anzahl
              d["anzahl"] == n)  # gewählt, wenn es die aktuelle Anzahl ist


# Bildschirm Einstellungen (Üben oder Prüfung).
def zeichne_einstellungen():
    kopfzeile("Üben einstellen" if einst["modus"] == "ueben" else "Prüfung einstellen", "Zurück")  # Kopfzeile je nach Modus
    karte(30, 84, 1140, 460)  # grosse Karte
    einstellungs_knoepfe(einst, True, einst["modus"] == "pruefung")  # Knöpfe; sperren ja, gemischt nur bei Prüfung
    knopf("Start", 680, 460, 460, 52, serie_starten, haupt=True)  # orange Startknopf


# Bildschirm mit einer Karte: links das Koordinatensystem, rechts die Aufgabe.
def zeichne_aufgabe():
    a = aufgabe  # kurzer Name für die aktuelle Karte
    art = "Hausaufgabe" if ha_laeuft else "Übung" if einst["modus"] == "ueben" else "Prüfung"  # Art der Serie als Text
    kopfzeile(f"{art}, Karte {nummer} von {einst['anzahl']}", "Zum Menü")   # Zeit erst am Schluss
    knopf("Theorie", 830, 14, 150, 36, lambda: theorie_oeffnen(THEORIESEITE[a["f"]["typ"]]))  # Knopf zur passenden Theorie
    koordinatensystem()  # Koordinatensystem links
    anteil = min(1, (py5.millis() - a.get("gezeigt_ab", 0)) / 1200)  # Animation: wächst in 1,2 Sekunden von 0 auf 1
    karte_zeichnen(a, a["geprueft"], anteil)  # Lösung zeichnen, nach dem Prüfen mit Vergleich
    karte(PANEL_X, 90, 460, 640)  # Karte rechts
    if a["geprueft"]:  # schon geprüft: Rückmeldung zeigen
        zeichne_rueckmeldung(a)  # Rückmeldung rechts
        knopf("Zur Auswertung" if nummer >= einst["anzahl"] else "Nächste Karte",  # letzte Karte? dann «Zur Auswertung»
              PANEL_X + 30, 650, 400, 54, naechste_karte, haupt=True)  # Knopf unten rechts
        return  # hier aufhören
    if a["art"] == "zeichnen":  # Graph zeichnen?
        zeichne_zeichnen(a)  # rechte Seite für Zeichnen
        bereit = len(a["punkte"]) == WERTEPAARE and a["nullstelle"] is not None  # Prüfen erst, wenn alle Punkte gesetzt sind
    else:  # sonst Gleichung ablesen
        zeichne_ablesen(a)  # rechte Seite für Ablesen
        bereit = True  # beim Ablesen sofort möglich
    knopf("Prüfen" if einst["modus"] == "ueben" else "Abgeben", PANEL_X + 30, 650, 400, 54,  # Üben: «Prüfen», Prüfung: «Abgeben»
          pruefen, aktiv=bereit, haupt=True)  # nur klickbar, wenn bereit


# Rechte Seite bei «Graph zeichnen»: Schritte, Knöpfe und Tipps.
def zeichne_zeichnen(a):
    text("Zeichne den Graphen zu", PANEL_X + 30, 112, 15, GRAU)  # Auftrag in Grau
    bunter_text(gleichung_teile(a["f"]), PANEL_X + 30, 134, 34)  # Gleichung gross und farbig
    schritte = [(GRUEN, besonderer_punkt(a["f"])[2] + " anklicken"),  # Liste der drei Schritte: Farbe und Text
                (ORANGE, f"Drei Wertepaare anklicken ({len(a['punkte'])} von {WERTEPAARE})"),  # Schritt 2 mit Zähler
                (ROT, "Nullstelle auf der x-Achse anklicken")]  # Schritt 3
    for i, (farbe, s) in enumerate(schritte):  # die drei Schritte, Nummer im Kreis
        jetzt = a["schritt"] == i + 1  # aktueller Schritt farbig, die anderen grau
        y = 224 + i * 44  # Höhe dieses Schritts
        py5.no_stroke()  # ohne Rand
        py5.fill(*(farbe if jetzt else (200, 206, 214)))  # Kreis farbig oder grau
        py5.circle(PANEL_X + 44, y, 28)  # Kreis zeichnen
        text(i + 1, PANEL_X + 44, y, 15, WEISS, py5.CENTER, True, mitte=True)  # Nummer weiss in den Kreis
        text(s, PANEL_X + 68, y, 17, farbe if jetzt else GRAU, fett=jetzt, mitte=True)  # Text daneben
    if a["schritt"] == 1:  # noch bei Schritt 1?
        knopf("Weiter", PANEL_X + 30, 360, 400, 44, lambda: a.update(schritt=2),  # erst klickbar, wenn der besondere Punkt gesetzt ist
              aktiv=a["punkt_q"] is not None)  # aktiv nur mit besonderem Punkt
    knopf("Alles löschen", PANEL_X + 30, 416, 400, 44,  # Knopf Alles löschen
          lambda: a.update(schritt=1, punkt_q=None, punkte=[], nullstelle=None))  # alles auf Anfang
    # Tipps beziehen sich direkt auf diese Aufgabe und zeigen es im Bild
    knopf("Tipp (−0,5 P)", PANEL_X + 30, 476, 400, 44,  # Tipp-Knopf
          lambda: a.update(tipps=a["tipps"] + 1), aktiv=a["tipps"] < 2)  # Klick: ein Tipp mehr; höchstens 2 Tipps
    f = a["f"]  # richtige Funktion
    bx, by, name = besonderer_punkt(f)  # Startpunkt für die Tipps
    start = "Bei x = 1 liegt der Punkt" if f["typ"] == "prop" else "Der y-Achsenabschnitt ist"  # Anfang vom Tipp-Text je nach Typ
    hoehe = wert(f, bx + 1) - by                        # so weit geht es nach 1 Schritt rechts
    tipps = (f"{start} ({zahl(bx)} | {zahl(by)}). Er ist grün markiert.",  # Text für Tipp 1
             f"Von dort 1 nach rechts und {zahl(abs(hoehe))} nach "  # Text für Tipp 2 ...
             f"{'oben' if hoehe > 0 else 'unten'}: So findest du den nächsten Punkt.")  # ... oben oder unten je nach Vorzeichen
    # Tipp 1: grüner Ring um den Startpunkt
    if a["tipps"] >= 1:  # mindestens 1 Tipp genommen?
        py5.no_fill()  # nicht füllen
        py5.stroke(*GRUEN)  # grüner Rand
        py5.stroke_weight(3)  # dicker Rand
        py5.circle(*zu_pixel(bx, by), 28)  # Ring um den Startpunkt
        py5.stroke_weight(1)  # Liniendicke wieder normal
    # Tipp 2: Steigungsdreieck vom Startpunkt aus
    if a["tipps"] >= 2:  # 2 Tipps genommen?
        dreieck(bx, by, hoehe)  # Dreieck einzeichnen
    for i in range(a["tipps"]):  # Tipp-Texte untereinander
        absatz(tipps[i], PANEL_X + 30, 530 + i * 52, 400, 50, 15, GRUEN if i == 0 else VIOLETT)  # Tipp 1 grün, Tipp 2 violett


# Rechte Seite bei «Gleichung ablesen»: Werte mit − und + einstellen.
def zeichne_ablesen(a):
    f = a["f"]  # richtige Funktion
    text("Welche Gleichung gehört zum Graphen?", PANEL_X + 30, 112, 15, GRAU)  # Auftrag in Grau
    bunter_text(gleichung_teile(dict(f, **a["wahl"])), PANEL_X + 30, 134, 34)  # Gleichung mit den gewählten Werten
    y = 210  # Höhe der ersten Zeile
    for name, werte, _ in PARAMETER[f["typ"]]:  # eine Zeile pro Wert (m, q oder a, d, e)
        text(name + " =", PANEL_X + 30, y + 25, 24, FARBE[name], fett=True, mitte=True)  # z. B. «m =» in seiner Farbe
        knopf("−", PANEL_X + 100, y, 50, 50, lambda n=name, w=werte: wert_aendern(a, n, w, -1),  # Minus-Knopf: Wert eine Stufe kleiner
              groesse=28)  # grosses Zeichen
        text(zahl(a["wahl"][name]), PANEL_X + 205, y + 25, 24, FARBE[name], py5.CENTER, True,  # eingestellter Wert in der Mitte
             mitte=True)  # Fortsetzung
        knopf("+", PANEL_X + 260, y, 50, 50, lambda n=name, w=werte: wert_aendern(a, n, w, 1),  # Plus-Knopf: Wert eine Stufe grösser
              groesse=28)  # grosses Zeichen
        y += 64  # nächste Zeile 64 Pixel tiefer
    knopf("Tipp (−0,5 P)", PANEL_X + 30, y + 10, 400, 44,  # Tipp-Knopf unter den Werten
          lambda: a.update(tipps=a["tipps"] + 1), aktiv=a["tipps"] < 2)  # Klick: ein Tipp mehr; höchstens 2 Tipps
    x0, y0 = basis(f)  # Startpunkt für die Tipps
    if a["tipps"] >= 2:  # 2 Tipps: Steigungsdreieck
        dreieck(x0, y0, wert(f, x0 + 1) - y0)  # vom Startpunkt 1 nach rechts
    if a["tipps"] >= 1:  # 1 Tipp: Startpunkt grün
        punkt(x0, y0, GRUEN, 16)  # grüner Punkt
    for i in range(a["tipps"]):  # Tipp-Texte untereinander
        absatz(TIPP_TEXT[f["typ"]][i], PANEL_X + 30, y + 70 + i * 44, 400, 44, 15,  # Text zum Tipp i
               GRUEN if i == 0 else VIOLETT)  # Tipp 1 grün, Tipp 2 violett
    if f["typ"] == "parabel":  # bei Parabeln kein Steigungsdreieck
        return  # hier aufhören
    knopf("Steigungsdreieck zeichnen", PANEL_X + 30, y + 160, 400, 44,  # Ein und Aus zum selbst Zeichnen
          lambda: a.update(dreieck_an=not a["dreieck_an"], dreieck=[]), a["dreieck_an"])  # Klick: ein oder aus, Punkte löschen; gewählt, wenn eingeschaltet
    if a["dreieck_an"]:  # eingeschaltet?
        hinweise = ["Klicke einen Punkt auf der Geraden an.",  # Hinweise je nach Anzahl Klicks
                    "Klicke einen zweiten Punkt auf der Geraden an.", ""]  # nach 2 Klicks kein Hinweis mehr
        text(hinweise[len(a["dreieck"])], PANEL_X + 30, y + 214, 15, VIOLETT)  # passenden Hinweis zeigen
    eigenes_dreieck(a, PANEL_X + 30, y + 214)  # selbst gezeichnetes Dreieck anzeigen


def eigenes_dreieck(a, tx, ty):  # a = Karte, tx, ty = wo der Text «m = Höhe : Breite» steht
    for x, y in a["dreieck"]:  # angeklickte Punkte violett
        punkt(x, y, VIOLETT, 12)  # violetter Punkt
    if len(a["dreieck"]) < 2:  # noch keine 2 Punkte? & len zählt, wie viele Elemente in einer Liste sind
        return  # dann noch kein Dreieck
    (x1, y1), (x2, y2) = sorted(a["dreieck"])  # Punkte nach x sortieren: links und rechts
    breite, hoehe = x2 - x1, y2 - y1  # wie weit nach rechts und nach oben
    py5.stroke(*VIOLETT)  # violetter Rand
    py5.stroke_weight(3)  # dicker Rand
    py5.fill(*VIOLETT, 45)  # durchsichtig violett füllen
    py5.triangle(*zu_pixel(x1, y1), *zu_pixel(x2, y1), *zu_pixel(x2, y2))  # Ecken: Punkt 1, waagrecht, senkrecht zu Punkt 2
    py5.stroke_weight(1)  # Liniendicke wieder normal
    px, py = zu_pixel((x1 + x2) / 2, y1)  # Mitte der waagrechten Seite
    schild(f"{zahl(breite)} nach rechts", px, py + (24 if hoehe > 0 else -24), VIOLETT)  # Beschriftung unten
    px, py = zu_pixel(x2, (y1 + y2) / 2)  # Mitte der senkrechten Seite
    schild(f"{zahl(abs(hoehe))} nach {'oben' if hoehe > 0 else 'unten'}", px + 70, py, VIOLETT)  # Beschriftung rechts
    if breite:  # nur Höhe : Breite zeigen, ausrechnen müssen die Kinder selbst
        bunter_text([("m = Höhe : Breite = ", TINTE), (f"{zahl(hoehe)} : {zahl(breite)}", VIOLETT)],  # «m = Höhe : Breite = −4 : 2»
                    tx, ty, 16, fett=True)  # Lage und Grösse


# Rückmeldung nach dem Prüfen (nur beim Üben): Punkte, allgemeine Formel und Lerntipp.
def zeichne_rueckmeldung(a):
    if einst["modus"] == "pruefung":  # in der Prüfung keine Rückmeldung
        return  # nichts zeigen
    f = a["f"]  # richtige Funktion
    punkte, zeilen, tipp = a["ergebnis"]  # Punkte, Textzeilen und Lerntipp aus bewerten()
    bunter_text(gleichung_teile(f), PANEL_X + 30, 112, 30)  # richtige Gleichung oben
    gut = punkte >= 3.5  # ab 3,5 Punkten gilt die Karte als gelöst
    titel = "Super!" if gut else "Teilweise richtig" if punkte >= 2 else "Das üben wir nochmals"  # Überschrift je nach Punkten
    text(titel, PANEL_X + 30, 166, 22, fett=True)  # Überschrift
    text(zahl(punkte) + " / 4 P", PANEL_X + 430, 166, 22, GRUEN if gut else ORANGE,  # Punkte rechts, grün oder orange
         py5.RIGHT, True)  # rechtsbündig, fett
    for i, z in enumerate(zeilen):  # jede Zeile der Bewertung
        text("• " + z, PANEL_X + 30, 208 + i * 26, 15)  # jede Zeile der Bewertung mit Punkt davor
    py5.no_stroke()                                 # allgemeine Formel
    py5.fill(*WEISS)  # weiss füllen
    py5.rect(PANEL_X + 30, 318, 400, 74, 6)  # weisser Kasten für die Formel
    text("Allgemein:", PANEL_X + 46, 330, 15, GRAU)  # Wort «Allgemein:»
    bunter_text(formel_teile(f["typ"]), PANEL_X + 140, 328, 18, fett=True)  # allgemeine Formel farbig
    hier = [("Hier:  ", GRAU)]  # darunter die Werte dieser Aufgabe
    for name, _, _ in PARAMETER[f["typ"]]:  # für jeden Wert (m, q oder a, d, e)
        hier += [(f"{name} = {zahl(f[name])}", FARBE[name]), ("    ", TINTE)]  # z. B. «m = 2» in seiner Farbe
    bunter_text(hier, PANEL_X + 46, 360, 16, fett=True)  # Zeile «Hier: m = ... q = ...»
    if tipp:  # nur wenn es einen Fehler gab:
        py5.fill(253, 236, 222)  # hell orange füllen
        py5.rect(PANEL_X + 30, 406, 400, 120, 6)  # oranger Kasten für den Lerntipp
        text("Lerntipp", PANEL_X + 46, 418, 16, (190, 100, 30), fett=True)  # Wort «Lerntipp»
        absatz(LERNTIPPS[tipp], PANEL_X + 46, 444, 370, 76, 15)  # Text vom Lerntipp
        knopf("Theorie dazu", PANEL_X + 30, 540, 400, 44,  # Knopf zur passenden Theorieseite
              lambda: theorie_oeffnen(THEORIESEITE[f["typ"]]))  # Klick: Theorie öffnen


# Bildschirm Auswertung am Ende einer Serie.
def zeichne_auswertung():
    s = letzte_serie  # die Serie, die gerade fertig wurde
    kopfzeile("Auswertung: " + art_name(s))  # Kopfzeile
    karte(30, 84, 650, 646)  # Karte links
    text("Deine Karten", 60, 104, 24, fett=True)  # Überschrift
    for i, a in enumerate(s["karten"]):  # jede Karte eine Zeile
        y = 150 + i * 36  # 36 Pixel Abstand pro Zeile
        p = a["ergebnis"][0]  # Punkte dieser Karte
        text(f"{i + 1}.", 60, y, 16, GRAU)  # Nummer
        text(RICHTUNG[a["art"]], 96, y + 2, 15, GRAU)  # Graph zeichnen oder Gleichung ablesen
        bunter_text(gleichung_teile(a["f"]), 260, y, 18)  # Gleichung farbig
        text(zahl(p) + " P", 520, y, 18, GRUEN if p >= 3.5 else ROT, fett=True)  # grün ab 3,5 Punkten, sonst rot
        if s["modus"] == "pruefung":  # Zeit nur bei Prüfungen
            text(zeit(a["zeit"]), 590, y + 2, 15, GRAU)  # Zeit dieser Karte
    karte(PANEL_X, 84, 460, 646)  # Karte rechts
    text(f"{prozent(s['karten'])} %", PANEL_X + 230, 116, 64, PETROL, py5.CENTER, True)  # grosse Prozentzahl
    total = sum(a["ergebnis"][0] for a in s["karten"])  # alle Punkte zusammengezählt
    text(f"{zahl(total)} von {4 * len(s['karten'])} Punkten", PANEL_X + 230, 206, 20,  # z. B. «18 von 20 Punkten»
         TINTE, py5.CENTER)  # Fortsetzung
    if s["modus"] == "pruefung":  # Prüfung?
        text("Zeit: " + zeit(pruefzeit([s])), PANEL_X + 230, 238, 17,  # Gesamtzeit zeigen
             GRAU, py5.CENTER)  # Fortsetzung
    tipp = haeufigster_tipp(s["karten"])  # häufigster Fehler der Serie
    if tipp:  # gibt es einen Fehler?
        text("Das solltest du noch üben:", PANEL_X + 30, 300, 17, fett=True)  # Überschrift
        absatz(LERNTIPPS[tipp], PANEL_X + 30, 330, 400, 100, 16)  # Lerntipp
    knopf("Als PDF speichern", PANEL_X + 30, 486, 400, 54, lambda: pdf_speichern([s]))  # nur diese Serie als PDF
    knopf("Nochmals", PANEL_X + 30, 560, 190, 54, serie_starten, haupt=True)  # gleiche Einstellungen nochmals
    knopf("Zum Menü", PANEL_X + 240, 560, 190, 54, lambda: gehe("menue"))  # zurück zur Startseite


# Bildschirm Theorie: links Beispielgraph mit Markierungen, rechts Reiter und Erklärungen.
def zeichne_theorie():
    t = THEORIE[theorie_seite]  # Inhalt der gewählten Seite aus der Liste THEORIE
    kopfzeile("Theorie")  # Kopfzeile
    knopf("Los geht's" if zurueck_zu == "start" else "Zurück", 1000, 14, 160, 36,  # beim ersten Start «Los geht's», sonst «Zurück»
          theorie_schliessen, haupt=zurueck_zu == "start")  # Klick: Theorie schliessen; orange beim ersten Start
    koordinatensystem()  # Koordinatensystem links
    kurve(t["f"], BLAU)  # Beispielgraph in Blau
    for m in t["marken"]:  # alle Markierungen ins Bild
        marke(m)  # Markierung zeichnen
    gleichungskasten(t["f"])  # Gleichung oben links
    karte(PANEL_X, 90, 460, 640)  # Karte rechts
    for i, s in enumerate(THEORIE):  # vier Reiter nebeneinander
        x = PANEL_X + 18 + i * 107  # x-Position vom Reiter i
        frei = i != 3 or stufe_frei(4)  # Parabel nur, wenn Stufe 4 frei ist
        knopf(s["tab"], x, 112, 101, 38, lambda i=i: theorie_tab(i), i == theorie_seite,  # Reiter-Knopf; gewählt, wenn es die offene Seite ist
              frei, groesse=14)  # aktiv, wenn frei; kleinere Schrift
        if not frei:  # gesperrt?
            schloss(x + 14, 129)  # Schloss auf den Reiter
    zusatz_marke(PANEL_X + 18 + 3 * 107 + 101, 112)  # Schild «Zusatz» am Reiter Parabel
    text(t["titel"], PANEL_X + 30, 166, 24, PETROL, fett=True)  # Titel der Seite
    if t["formel"]:  # gibt es eine Formel?
        bunter_text(formel_teile(t["formel"]), PANEL_X + 30, 204, 30, fett=True)  # allgemeine Formel farbig
    y = 262 if t["formel"] else 214  # ohne Formel beginnen die Blöcke weiter oben
    for farbe, zeichen, titel, inhalt in t["bloecke"]:  # vier Erklär-Blöcke untereinander
        py5.no_stroke()  # ohne Rand
        py5.fill(*farbe)  # Farbe vom Block
        py5.circle(PANEL_X + 46, y + 13, 32)  # farbiger Kreis
        text(zeichen, PANEL_X + 46, y + 13, 18, WEISS, py5.CENTER, True, mitte=True)  # Buchstabe genau in der Mitte vom Kreis
        text(titel, PANEL_X + 76, y, 18, farbe, fett=True)  # Überschrift in der gleichen Farbe
        absatz(inhalt, PANEL_X + 76, y + 28, 360, 70, 15)  # Erklärtext mit Zeilenumbruch
        y += 112  # nächster Block 112 Pixel tiefer


# Bildschirm «Mein Stand»: links Wochenübersicht, rechts die eigenen Serien.
def zeichne_stand():
    eigene = sorted((s for s in lernstand if s["name"] == schueler), key=datum, reverse=True)  # eigene Serien, neueste zuerst
    kopfzeile("Mein Stand", "Zum Menü")  # Kopfzeile
    karte(30, 84, 530, 646)  # Karte links
    text("Wöchentliche Zusammenfassung", 60, 106, 22, fett=True)  # Überschrift
    for x, t in ((60, "Woche"), (250, "Karten"), (340, "richtig"), (440, "Prüfungszeit")):  # Spaltennamen
        text(t, x, 156, 14, GRAU)  # grau und klein
    heute = datetime.now()  # heutiges Datum
    montag = datetime(heute.year, heute.month, heute.day) - timedelta(days=heute.weekday())  # Montag dieser Woche um 0 Uhr
    for k in range(4):  # diese Woche und die 3 Wochen davor
        von = montag - timedelta(weeks=k)  # Beginn der Woche k
        teil = [s for s in eigene if von <= datum(s) < von + timedelta(weeks=1)]  # Serien in dieser Woche
        ks, sek = karten_von(teil), pruefzeit(teil)  # Karten und Prüfungszeit dieser Woche
        y = 186 + k * 46  # Höhe dieser Zeile
        text("diese Woche" if k == 0 else f"ab {von:%d.%m.}", 60, y, 17, fett=k == 0)  # «diese Woche» oder z. B. «ab 16.11.»
        text(len(ks), 250, y, 17)  # Anzahl Karten
        text(f"{prozent(ks)} %" if ks else "", 340, y, 17,  # Prozent, nur wenn es Karten gibt
             GRUEN if prozent(ks) >= 87 else ORANGE, fett=True)  # grün ab 87 %, sonst orange
        text(zeit(sek) if sek else "", 440, y, 17)  # Prüfungszeit, nur wenn es eine gibt
    alle = karten_von(eigene)  # alle Karten überhaupt
    text(f"Gesamt: {len(eigene)} Serien, {len(alle)} Karten, {prozent(alle)} % richtig",  # Gesamtzeile
         60, 384, 17, fett=True)  # Lage, Grösse, fett
    naechste = [i for i in FREI_NACH if not stufe_frei(i)]  # Stufen, die noch gesperrt sind
    absatz(frei_text(naechste[0]) if naechste else "Alle Stufen sind frei.", 60, 414, 470, 44,  # Hinweis zur nächsten Stufe
           15, GRAU if naechste else GRUEN)  # grau, oder grün wenn alles frei ist
    tipp = haeufigster_tipp(alle)  # häufigster Fehler überhaupt
    if tipp:  # gibt es einen?
        text("Das solltest du noch üben:", 60, 466, 17, PETROL, fett=True)  # Überschrift
        absatz(LERNTIPPS[tipp], 60, 496, 470, 90, 16)  # Lerntipp
    dokumentliste(eigene, 590, "Meine Serien", mit_name=False)  # rechts: Liste der eigenen Serien


# Bildschirm der Lehrperson: links Klassenübersicht, rechts Dokumente.
def zeichne_lehrperson():
    kopfzeile("Lehrperson", "Abmelden", "login")  # Kopfzeile mit Abmelden
    knopf("Hausaufgabe", 830, 14, 150, 36, lambda: gehe("hausaufgabe"))  # zweiter Knopf oben
    karte(30, 84, 530, 646)  # Karte links
    text("Klassenübersicht", 60, 104, 22, fett=True)  # Überschrift
    text("Name anklicken: nur diese Dokumente zeigen.", 60, 134, 14, GRAU)  # Hinweis
    for x, t in ((60, "Name"), (170, "Serien"), (235, "Karten"), (300, "richtig"),  # Spaltennamen und ihre x-Position
                 (370, "Prüfungszeit"), (470, "Hausaufg.")):  # Fortsetzung
        text(t, x, 162, 13, GRAU)  # grau und klein
    for i, name in enumerate(klasse()):  # eine Zeile pro Kind
        y = 186 + i * 21  # 21 Pixel pro Zeile
        serien = [s for s in lernstand if s["name"] == name]  # Serien dieses Kindes
        ks, sek = karten_von(serien), pruefzeit(serien)  # Karten und Prüfungszeit dieses Kindes
        if name == filter_name:  # gewähltes Kind hell orange hinterlegt
            py5.no_stroke()  # ohne Rand
            py5.fill(253, 236, 222)  # hell orange
            py5.rect(48, y - 2, 500, 21, 4)  # Streifen hinter der Zeile
        text(name, 60, y, 14, fett=name == filter_name)  # Name, fett wenn gewählt
        text(len(serien), 170, y, 14)  # Anzahl Serien
        text(len(ks), 235, y, 14)  # Anzahl Karten
        text(f"{prozent(ks)} %" if ks else "", 300, y, 14)  # Prozent
        text(zeit(sek) if sek else "", 370, y, 14)  # Prüfungszeit
        if hausaufgabe:  # Spalte Hausaufgabe nur, wenn es eine gibt
            fertig = ha_erledigt(name)  # hat das Kind sie erledigt?
            text("erledigt" if fertig else "offen", 470, y, 14, GRUEN if fertig else ORANGE)  # grün erledigt, orange offen
        flaeche(48, y - 2, 500, 21, lambda n=name: filter_setzen(n))  # ganze Zeile klickbar
    serien = [s for s in lernstand if filter_name in (None, s["name"])]  # alle Serien oder nur die des gewählten Kindes
    titel = "Dokumente von " + filter_name if filter_name else "Alle Dokumente"  # Titel je nach Filter
    dokumentliste(sorted(serien, key=datum, reverse=True), 590, titel, mit_name=True)  # rechts: Dokumentliste, neueste zuerst


# Bildschirm, auf dem die Lehrperson eine Hausaufgabe erteilt oder beendet.
def zeichne_hausaufgabe():
    kopfzeile("Hausaufgabe erteilen", "Zurück", "lehrperson")  # Kopfzeile mit Zurück
    karte(30, 84, 1140, 460)  # obere Karte
    einstellungs_knoepfe(ha_entwurf, False, True)  # gleiche Knöpfe wie beim Üben, ohne Sperre, immer gemischt
    knopf("Hausaufgabe erteilen", 680, 460, 460, 52, ha_erteilen, haupt=True)  # oranger Knopf
    karte(30, 560, 1140, 170)  # untere Karte: aktuelle Hausaufgabe
    if not hausaufgabe:  # keine Hausaufgabe?
        text("Im Moment gibt es keine Hausaufgabe.", 60, 590, 18, GRAU)  # Hinweis
        return  # hier aufhören
    namen = klasse()  # alle Kinder
    fertig = [n for n in namen if ha_erledigt(n)]  # wer ist fertig?
    text("Aktuelle Hausaufgabe", 60, 580, 20, fett=True)  # Überschrift
    text(ha_text(hausaufgabe) + f", erteilt am {datum(hausaufgabe):%d.%m.%Y}", 60, 612, 16)  # Beschreibung mit Datum
    text(f"{len(fertig)} von {len(namen)} erledigt", 60, 640, 16, GRUEN, fett=True)  # wie viele fertig sind
    offen = [n for n in namen if n not in fertig]  # wer fehlt noch?
    if offen:  # fehlt noch jemand?
        absatz("Noch offen: " + ", ".join(offen), 60, 668, 580, 56, 14, GRAU)  # Namen aufzählen
    knopf("Hausaufgabe beenden", 680, 600, 460, 50, ha_beenden)  # Knopf zum Beenden


# Klick auf einen Namen: nur dessen Dokumente zeigen (nochmals klicken = wieder alle).
def filter_setzen(name):
    global filter_name, seite  # diese Variablen ausserhalb der Funktion ändern
    filter_name, seite = (None if filter_name == name else name), 0  # gleicher Name nochmals = Filter weg; Seite auf 0


def dokumentliste(serien, x, titel, mit_name):  # serien = Liste, x = linker Rand, titel = Überschrift, mit_name = Namen zeigen?
    """Liste der gespeicherten Serien zum Anwählen und als PDF speichern."""
    global seite  # Variable ausserhalb der Funktion ändern
    karte(x, 84, 580, 646)  # Karte
    text(titel, x + 30, 104, 22, fett=True)  # Überschrift
    text("Anklicken zum Auswählen, dann als PDF speichern.", x + 30, 134, 14, GRAU)  # Hinweis
    seiten = max(1, math.ceil(len(serien) / 10))  # 10 Serien pro Seite
    seite = min(seite, seiten - 1)  # nicht weiter als die letzte Seite
    for i, s in enumerate(serien[seite * 10:seite * 10 + 10]):  # nur die Serien der aktuellen Seite
        y = 164 + i * 44  # Höhe dieser Zeile
        drin = schluessel(s) in auswahl  # ist diese Serie angewählt?
        py5.stroke(*LINIE)  # Randfarbe
        py5.fill(*((253, 236, 222) if drin else WEISS))  # hell orange wenn angewählt, sonst weiss
        py5.rect(x + 20, y, 540, 38, 6)  # Zeile als Rechteck
        py5.stroke(*(AKZENT if drin else LINIE))  # Rand vom Kästchen
        py5.fill(*(AKZENT if drin else WEISS))  # Kästchen orange oder weiss
        py5.rect(x + 32, y + 9, 20, 20, 4)  # Kästchen zum Anhaken
        if drin:  # angewählt?
            haken(x + 42, y + 19)  # Häkchen ins Kästchen
        teile = [s["name"]] if mit_name else []  # bei der Lehrperson mit Namen
        teile += [f"{datum(s):%d.%m. %H:%M}", art_name(s), f"Stufe {s['stufe']}"]  # Datum, Art und Stufe dazu
        text("   ".join(teile), x + 66, y + 19, 15, mitte=True)  # alles mit Abstand in eine Zeile
        text(f"{prozent(s['karten'])} %", x + 545, y + 19, 15, PETROL, py5.RIGHT, True,  # Prozent rechts
             mitte=True)  # Fortsetzung
        flaeche(x + 20, y, 540, 38, lambda k=schluessel(s): auswahl.symmetric_difference_update({k}))  # Klick: anwählen oder wieder abwählen
    if not serien:  # Liste leer?
        text("Noch keine Serien gespeichert.", x + 30, 176, 16, GRAU)  # Hinweis
    knopf("<", x + 20, 614, 50, 40, lambda: blaettern(-1), aktiv=seite > 0)  # eine Seite zurück
    text(f"Seite {seite + 1} von {seiten}", x + 135, 634, 15, GRAU, py5.CENTER, mitte=True)  # Seitenzahl
    knopf(">", x + 200, 614, 50, 40, lambda: blaettern(1), aktiv=seite < seiten - 1)  # eine Seite vor
    keys = {schluessel(s) for s in serien}  # Kennungen aller Serien in der Liste
    alle_drin = keys and keys <= auswahl  # sind schon alle angewählt?
    knopf("Keine auswählen" if alle_drin else "Alle auswählen", x + 270, 614, 290, 40,  # Text je nach Zustand
          lambda: auswahl.difference_update(keys) if alle_drin else auswahl.update(keys))  # Klick: alle abwählen oder alle anwählen
    gewaehlt = [s for s in lernstand if schluessel(s) in auswahl]  # alle angewählten Serien
    knopf(f"Auswahl als PDF speichern ({len(gewaehlt)})", x + 20, 670, 540, 46,  # Knopf PDF mit Anzahl
          lambda: pdf_speichern(gewaehlt), aktiv=bool(gewaehlt), haupt=True)  # Klick: PDF; nur aktiv, wenn etwas gewählt ist


# Blättern in der Dokumentliste (schritt = −1 zurück, +1 vor).
def blaettern(schritt):
    global seite  # Variable ausserhalb der Funktion ändern
    seite += schritt  # eine Seite weiter oder zurück


# --- 8. PDF ------------------------------------------------------------------
# [KI] Code: Claude. Unser Prompt (sinngemäss):
#   «Resultat als PDF statt Mail. Lehrperson wählt Dokumente einzeln aus.
#    Oben die Zusammenfassung, darunter Details und Aufgaben als Bild.»
#   Unsere Vorgaben: PDF statt Mail (Datenschutz), Aufbau des PDFs.
# Kopf jeder PDF-Seite: Logo, Programmname, Untertitel, oranger Strich und Titel.
def pdf_kopf(g, titel, untertitel):
    logo(40, 32, 44, g)  # Logo oben links
    text("Funktionsgraphen-Trainer", 96, 34, 16, PETROL, fett=True, g=g)  # Programmname
    text(untertitel, 96, 58, 11, GRAU, g=g)  # Untertitel
    g.no_stroke()  # ohne Rand
    g.fill(*AKZENT)  # orange füllen
    g.rect(40, 90, 515, 3)  # oranger Strich
    text(titel, 40, 104, 18, fett=True, g=g)  # Titel


def pdf_tabelle(g, y, spalten, zeilen, titel):  # g = PDF, y = Höhe, spalten = (x, Name), zeilen = Werte, titel = Überschrift
    """Tabelle ins PDF schreiben, bei Bedarf auf einer neuen Seite weiter."""
    text(titel, 40, y, 13, PETROL, fett=True, g=g)  # Überschrift der Tabelle
    y += 24  # Wo? Spaltennamen darunter
    for x, t in spalten:  # für jede Spalte
        text(t, x, y, 10, GRAU, fett=True, g=g)  # Spaltenname grau und fett
    for werte in zeilen:  # für jede Zeile
        y += 20  # jede Zeile 20 Punkte tiefer
        if y > 800:  # Seite voll: neue Seite
            g.next_page()  # neue Seite
            pdf_kopf(g, titel + " (Fortsetzung)", "")  # Kopf auf der neuen Seite
            y = 140  # oben weiterschreiben
        for (x, _), w in zip(spalten, werte):  # jeden Wert in seine Spalte
            text(w, x, y, 10, g=g)  # Wert schreiben
    return y + 40  # zurückgeben, wo die Tabelle endet


# Erstellt ein PDF mit den ausgewählten Serien und öffnet es.
def pdf_speichern(serien):
    serien = sorted(serien, key=lambda s: (s["name"], s["datum"]))  # nach Name und Datum sortieren
    namen = sorted({s["name"] for s in serien})  # alle Namen, jeder nur einmal
    wer = namen[0] if len(namen) == 1 else "Klasse"  # ein Name oder «Klasse»
    os.makedirs(RESULTATE, exist_ok=True)  # Ordner Resultate anlegen, falls er fehlt
    pfad = os.path.join(RESULTATE, f"Resultate_{wer}_{datetime.now():%Y-%m-%d_%H-%M-%S}.pdf")  # Dateiname mit Datum und Uhrzeit
    g = py5.create_graphics(595, 842, py5.PDF, pfad)  # PDF als Zeichenfläche, A4 = 595 × 842 Punkte
    g.begin_draw()  # ab jetzt wird ins PDF gezeichnet
    # oben: kurze Zusammenfassung pro Kind
    pdf_kopf(g, "Übersicht: " + wer, f"erstellt am {datetime.now():%d.%m.%Y}")  # Kopf der ersten Seite
    zeilen = []  # leere Liste für die Zeilen
    for name in namen:  # für jedes Kind
        eigene = [s for s in serien if s["name"] == name]  # Serien dieses Kindes
        ks, sek = karten_von(eigene), pruefzeit(eigene)  # Karten und Prüfungszeit
        fehler = haeufigster_tipp(ks)  # häufigster Fehler
        ha = ("erledigt" if ha_erledigt(name) else "offen") if hausaufgabe else ""  # Hausaufgabe erledigt oder offen
        zeilen.append((name, len(eigene), len(ks), f"{prozent(ks)} %", zeit(sek) if sek else "",  # Zeile: Name, Serien, Karten, Prozent, Zeit ...
                       FEHLER_NAME.get(fehler, ""), ha))  # ... Fehler und Hausaufgabe
    y = pdf_tabelle(g, 140, ((40, "Name"), (120, "Serien"), (170, "Karten"), (220, "Durchschnitt"),  # Tabelle schreiben; y = wo sie endet
                             (295, "Prüfungszeit"), (370, "häufigster Fehler"),  # Fortsetzung Spalten
                             (480, "Hausaufgabe")), zeilen, "Kurzzusammenfassung pro Kind")  # Fortsetzung Spalten und Titel
    # danach: alle Serien als Tabelle
    zeilen = []  # neue leere Liste
    for nr, s in enumerate(serien, 1):  # jede Serie mit Nummer ab 1
        ks = s["karten"]  # Karten der Serie
        sek = pruefzeit([s])  # Prüfungszeit der Serie
        zeilen.append((nr, s["name"], f"{datum(s):%d.%m.%Y}", art_name(s), s["stufe"], len(ks),  # Zeile: Nr, Name, Datum, Art, Stufe, Karten ...
                       zahl(sum(a["ergebnis"][0] for a in ks)), f"{prozent(ks)} %",  # ... Punkte, Prozent ...
                       zeit(sek) if sek else ""))  # ... Zeit
    if y > 700:  # zu wenig Platz: neue Seite
        g.next_page()  # neue Seite
        pdf_kopf(g, "Übersicht: " + wer, "")  # Kopf
        y = 140  # oben weiterschreiben
    pdf_tabelle(g, y, ((40, "Nr"), (65, "Name"), (140, "Datum"), (210, "Art"), (295, "Stufe"),  # zweite Tabelle: Spalten
                       (340, "Karten"), (395, "Punkte"), (450, "Prozent"), (505, "Zeit")),  # Fortsetzung
                zeilen, "Alle Serien")  # Zeilen und Titel
    # danach jede Serie mit allen Karten als Bild, 4 Karten pro Seite
    for nr, s in enumerate(serien, 1):  # jede Serie
        ks = s["karten"]  # Karten der Serie
        for start in range(0, len(ks), 4):  # je 4 Karten auf eine Seite
            g.next_page()  # neue Seite
            pdf_kopf(g, f"Serie {nr}: {art_name(s)}, Stufe {s['stufe']} ({STUFEN[s['stufe']]})",  # Titel mit Serie, Art und Stufe
                     f"{s['name']}, {datum(s):%d.%m.%Y %H:%M}")  # Untertitel: Name und Datum
            if start == 0:  # nur auf der ersten Seite der Serie:
                total = zahl(sum(a["ergebnis"][0] for a in ks))  # Punkte zusammenzählen
                text(f"{prozent(ks)} %   ({total} von {4 * len(ks)} Punkten)", 40, 136, 14,  # Prozent und Punkte
                     PETROL, fett=True, g=g)  # Farbe und fett
                tipp = haeufigster_tipp(ks)  # häufigster Fehler
                if tipp:  # gibt es einen?
                    absatz("Lerntipp: " + LERNTIPPS[tipp], 40, 158, 515, 30, 11, g=g)  # Lerntipp hinschreiben
                bunter_text([("Blau: richtiger Graph   ", BLAU), ("Orange: eigene Lösung   ", ORANGE),  # Farblegende
                             ("Grün: besonderer Punkt   ", GRUEN), ("Rot: Nullstelle", ROT)],  # Fortsetzung
                            40, 182, 10, g=g)  # Lage und Grösse
            for j, a in enumerate(ks[start:start + 4]):  # die Karten dieser Seite
                cx, cy = 40 + j % 2 * 265, 210 + j // 2 * 310  # Position: 2 Spalten, 2 Zeilen
                p = a["ergebnis"][0]  # Punkte dieser Karte
                info = f"Karte {start + j + 1}: {RICHTUNG[a['art']]}"  # Nummer und Art
                if s["modus"] == "pruefung":  # Prüfung?
                    info += ",  " + zeit(a["zeit"])  # Zeit anhängen
                text(info, cx, cy, 10, GRAU, g=g)  # Info-Zeile
                bunter_text(gleichung_teile(a["f"]), cx, cy + 14, 14, g=g)  # Gleichung farbig
                text(zahl(p) + " / 4 P", cx + 250, cy + 14, 14, GRUEN if p >= 3.5 else ROT,  # Punkte rechts
                     py5.RIGHT, True, g)  # rechtsbündig, fett, ins PDF
                k = 250 / 640                           # Koordinatensystem verkleinern
                g.push_matrix()  # Zeichenzustand merken
                g.translate(cx, cy + 40)  # an die Stelle der Karte schieben
                g.scale(k)  # verkleinern
                g.translate(-(KS_X - 20), -(KS_Y - 20))  # Koordinatensystem an den Anfang schieben
                koordinatensystem(g)  # gleiche Funktion wie am Bildschirm
                karte_zeichnen(a, True, 1, g)  # Lösung und richtigen Graphen zeichnen
                g.pop_matrix()  # Zeichenzustand zurücksetzen
    g.end_draw()  # fertig gezeichnet
    g._instance.dispose()                               # erst jetzt ist das PDF fertig
    zeige_hinweis("PDF gespeichert: Resultate/" + os.path.basename(pfad))  # Meldung unten
    try:                                                # PDF gleich öffnen
        if sys.platform.startswith("win"):  # Windows?
            os.startfile(pfad)  # Windows
        else:  # sonst:
            subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", pfad])  # Mac oder Linux
    except OSError:  # klappt das Öffnen nicht, einfach weiter
        pass  # nichts tun


# --- 9. py5: Start, Zeichnen, Maus, Tastatur ---------------------------------
# [KI] Code: Claude. Unser Prompt (sinngemäss):
#   «Umsetzung mit py5 im Vollbild, Login mit Passwortliste.» Danach Korrekturen
#    nach unseren Fehlermeldungen (Login, Start unter Windows).
#   Unsere Vorgaben: Testen auf unseren Computern, Fehler gefunden und gemeldet.
# py5 ruft settings() einmal ganz am Anfang auf: Art und Grösse vom Fenster.
def settings():
    py5.full_screen()                                # ganzer Bildschirm
    py5.pixel_density(py5.display_density())         # z.B. Mac Retina
    py5.smooth(8)  # Kanten glätten


# py5 ruft setup() einmal beim Start auf: Grösse berechnen, Schriften laden,
# Passwörter und gespeicherte Daten lesen.
def setup():
    global skala, rand_x, rand_y, SCHRIFT, FETT, lernstand, hausaufgabe  # diese Variablen ausserhalb der Funktion ändern
    skala = min(py5.width / BREITE, py5.height / HOEHE)  # wie stark vergrössern, damit alles auf den Bildschirm passt
    rand_x, rand_y = (py5.width - BREITE * skala) / 2, (py5.height - HOEHE * skala) / 2  # Rand links und oben, damit das Bild in der Mitte ist
    SCHRIFT = py5.create_font("SansSerif", 32)  # normale Schrift
    FETT = py5.create_font("SansSerif.bold", 32)  # fette Schrift
    if os.path.exists(PASSWOERTER):  # gibt es die Passwortliste?
        with open(PASSWOERTER, encoding="utf-8-sig") as datei:  # Datei öffnen; utf-8-sig verträgt Dateien aus Windows Editor
            for zeile in datei:  # jede Zeile lesen
                # nur Zeilen mit ; und ohne # am Anfang
                if ";" in zeile and not zeile.startswith("#"):
                    name, passwort = zeile.strip().split(";")[:2]  # z. B. «Mia;Kaktus48»
                    konten[name.lower()] = (name, passwort)  # Name klein als Schlüssel, z. B. «mia»
    else:  # ohne Liste: zwei Testkonten
        konten.update(test=("Test", "1234"), lehrperson=("Lehrperson", "1234"))  # Test/1234 und Lehrperson/1234
    lernstand = laden(LERNSTAND, [])  # gespeicherte Serien laden
    hausaufgabe = laden(HAUSAUFGABE, None)  # aktuelle Hausaufgabe laden


def scharf_zeichnen():
    """Schräge Linien ohne Treppchen: Java soll Linien nicht auf Pixel runden."""
    try:  # versuchen (klappt nicht überall)
        from jpype import JClass  # Zugang zu Java
        hinweise = JClass("java.awt.RenderingHints")  # Java-Einstellungen fürs Zeichnen
        g2 = py5.get_current_sketch()._instance.g.g2  # die Java-Zeichenfläche von py5 holen
        g2.setRenderingHint(hinweise.KEY_STROKE_CONTROL, hinweise.VALUE_STROKE_PURE)  # Linien genau, nicht auf Pixel gerundet
        g2.setRenderingHint(hinweise.KEY_TEXT_ANTIALIASING, hinweise.VALUE_TEXT_ANTIALIAS_ON)  # Text weich zeichnen
    except Exception:  # klappt es nicht ...
        pass  # ... einfach weiter


# Welcher Bildschirm-Name zu welcher Zeichen-Funktion gehört. draw() ruft die passende auf.
BILDSCHIRME = {"login": zeichne_login, "menue": zeichne_menue,  # Name -> Funktion
               "einstellungen": zeichne_einstellungen, "aufgabe": zeichne_aufgabe,  # Fortsetzung
               "auswertung": zeichne_auswertung, "theorie": zeichne_theorie,  # Fortsetzung
               "stand": zeichne_stand, "lehrperson": zeichne_lehrperson,  # Fortsetzung
               "hausaufgabe": zeichne_hausaufgabe}  # Ende


# py5 ruft draw() etwa 60 Mal pro Sekunde auf und zeichnet jedes Mal alles neu.
def draw():
    scharf_zeichnen()  # Linien glatt zeichnen
    knoepfe.clear()  # Knopfliste leeren, sie wird gleich neu gefüllt
    py5.background(*HINTERGRUND)  # Hintergrund petrol
    py5.translate(rand_x, rand_y)  # Zeichenfläche in die Mitte schieben
    py5.scale(skala)  # und vergrössern
    BILDSCHIRME[bildschirm]()  # aktuellen Bildschirm zeichnen
    if py5.millis() < hinweis_bis:  # Meldung unten, solange die Zeit nicht vorbei ist
        py5.text_font(SCHRIFT, 16)  # Schrift
        b = py5.text_width(hinweis) + 40  # Breite vom Kasten
        py5.no_stroke()  # ohne Rand
        py5.fill(*TINTE)  # dunkel füllen
        py5.rect(600 - b / 2, 690, b, 44, 8)  # dunkler Kasten unten in der Mitte
        text(hinweis, 600, 712, 16, WEISS, py5.CENTER, mitte=True)  # Text weiss in die Mitte


# Merkt sich, in welches Feld (Name oder Passwort) gerade getippt wird.
def feld_waehlen(feld):
    global aktives_feld  # Variable ausserhalb der Funktion ändern
    aktives_feld = feld  # neues Feld merken


# Klick auf «Anmelden» oder Enter: Name und Passwort prüfen.
def anmelden():
    global schueler, meldung, theorie_gesehen, filter_name, hinweis_bis  # diese Variablen ausserhalb der Funktion ändern
    name = eingabe["name"].strip().lower()  # eingegebener Name, klein geschrieben
    hinweis_bis = 0  # alte Meldung ausblenden
    if name in konten and konten[name][1] == eingabe["passwort"]:  # Name bekannt und Passwort richtig?
        schueler, meldung, theorie_gesehen, filter_name = konten[name][0], "", False, None  # Name merken, Meldung leeren, Theorie neu zeigen, kein Filter
        eingabe.update(name="", passwort="")  # Felder leeren
        feld_waehlen("name")  # Cursor wieder ins Namensfeld
        auswahl.clear()  # keine Dokumente angewählt
        gehe("lehrperson" if name == "lehrperson" else "menue")  # Lehrperson oder Kind
    else:  # sonst Fehlermeldung
        meldung, eingabe["passwort"] = "Vorname oder Passwort stimmt nicht.", ""  # Fehlermeldung, Passwort leeren


# py5 ruft key_pressed() bei jedem Tastendruck auf (nur auf der Anmeldeseite wichtig).
def key_pressed():
    if bildschirm != "login":  # nur auf der Anmeldeseite tippen
        return  # sonst nichts tun
    if py5.key == py5.TAB or (py5.key in (py5.ENTER, py5.RETURN) and aktives_feld == "name"):  # Tab oder Enter im Namen: zum anderen Feld
        feld_waehlen("passwort" if aktives_feld == "name" else "name")  # anderes Feld wählen
    elif py5.key in (py5.ENTER, py5.RETURN):  # Enter im Passwort: anmelden
        anmelden()  # anmelden
    elif py5.key == py5.BACKSPACE:  # Löschtaste: letztes Zeichen weg
        eingabe[aktives_feld] = eingabe[aktives_feld][:-1]  # alles ausser dem letzten Zeichen
    elif isinstance(py5.key, str) and py5.key.isprintable():  # normales Zeichen: anhängen
        eingabe[aktives_feld] += py5.key  # Zeichen anhängen


# py5 ruft mouse_pressed() bei jedem Mausklick auf.
def mouse_pressed():
    for x, y, b, h, aktion in reversed(knoepfe):  # zuerst prüfen, ob ein Knopf getroffen wurde
        if maus_ueber(x, y, b, h):  # Maus auf diesem Knopf?
            aktion()  # Aktion des Knopfs ausführen
            return  # fertig
    a = aufgabe  # aktuelle Karte
    if bildschirm != "aufgabe" or a["geprueft"] \
            or not maus_ueber(KS_X - 10, KS_Y - 10, KS_GROESSE + 20, KS_GROESSE + 20):  # sonst zählen nur Klicks ins Koordinatensystem einer offenen Karte
        return  # dann nichts tun
    x, y = zu_welt(*maus())  # Klick in Mathe-Koordinaten umrechnen
    x, y = round(x * 2) / 2, round(y * 2) / 2              # auf halbe Einheiten einrasten
    x, y = max(-6, min(6, x)), max(-6, min(6, y))  # nicht ausserhalb von −6 bis 6
    # Gleichung ablesen: Klicks für das selbst gezeichnete Steigungsdreieck
    if a["art"] == "ablesen":  # Gleichung ablesen?
        if a.get("dreieck_an"):  # Dreieck-Modus eingeschaltet?
            a["dreieck"] = a["dreieck"][-1:] + [(x, y)] if len(a["dreieck"]) < 2 else [(x, y)]  # höchstens 2 Punkte, ein dritter Klick beginnt neu
            if len(a["dreieck"]) == 2 and a["dreieck"][0][0] == x:  # gleiches x wie der erste Punkt?
                a["dreieck"] = [(x, y)]                     # gleiche x-Stelle gibt kein Dreieck
    else:  # sonst: Graph zeichnen
        # Graph zeichnen: je nach Schritt den passenden Punkt setzen
        if a["schritt"] == 1:  # Schritt 1?
            a["punkt_q"] = (x, y)  # Schritt 1: besonderer Punkt
        elif a["schritt"] == 2:  # Schritt 2?
            if (x, y) in a["punkte"]:  # Punkt schon gesetzt?
                a["punkte"].remove((x, y))                  # nochmals klicken = entfernen
            elif len(a["punkte"]) < WERTEPAARE:  # noch nicht 3 Punkte?
                a["punkte"].append((x, y))  # Punkt hinzufügen
                if len(a["punkte"]) == WERTEPAARE:  # jetzt 3 Punkte?
                    a["schritt"] = 3  # nach 3 Punkten weiter zu Schritt 3
        else:  # sonst Schritt 3
            a["nullstelle"] = x  # Schritt 3: Nullstelle (nur x zählt)


# Startet das Programm (nur wenn man genau diese Datei ausführt).
if __name__ == "__main__":  # nur wenn diese Datei gestartet wird
    py5.run_sketch()  # Programm starten
