<!-- Plotoria – Lehrerhandreichung. Anhang A wird von docs/design/erzeuge-anhang-a.js aus js/library.js erzeugt (zwischen den Markierungen). -->
# Plotoria – Lehrerhandreichung

**Funktionsplotter für Arbeitsblätter, Schulaufgaben und Unterricht am bayerischen Gymnasium**

Stand: 13.12.2026 · Fassung 1.0 für die Fachschaft · Zu Plotoria 3.1

> **Wie diese Handreichung zu lesen ist.** Sie beschreibt, was Plotoria kann und wie sich das im Unterricht und bei der Vorbereitung von Schulaufgaben nutzen lässt. Die Bedienung stützt sich auf die Bedienungsanleitung, den Quelltext und einen frischen Durchlauf der laufenden Anwendung (die Bilder sind echte Bildschirmfotos). Die Unterrichtsvorschläge sind fachdidaktische Vorschläge, noch nicht in der Klasse erprobt. Was angenommen wurde oder noch fehlt, steht gesammelt im Kapitel [Annahmen, Lücken und offene Fragen](#17-annahmen-lücken-und-offene-fragen). Wer es eilig hat, liest Kapitel 2 („Schnellstart“) und den Anhang B („Checkliste vor der Stunde“). Fertige Stundenverläufe stehen in Anhang D, Technik und Datenschutz für die Schul-IT in Anhang E.

## Inhalt

1. [Überblick: Was Plotoria ist und was nicht](#1-überblick-was-plotoria-ist-und-was-nicht)
2. [Schnellstart in fünf Minuten](#2-schnellstart-in-fünf-minuten)
3. [Die Oberfläche im Überblick](#3-die-oberfläche-im-überblick)
4. [Eingabe: Terme, Definitionsbereiche, Scharen, Parameter](#4-eingabe-terme-definitionsbereiche-scharen-parameter)
5. [Analysis: Kurvendiskussion, Tangente, Integral](#5-analysis-kurvendiskussion-tangente-integral)
6. [Aufgabenbibliothek und Graph-Generator](#6-aufgabenbibliothek-und-graph-generator)
7. [Skizzieren und prüfen](#7-skizzieren-und-prüfen)
8. [Wertetabellen, Stochastik und Messwerte](#8-wertetabellen-stochastik-und-messwerte)
9. [Darstellung: Raster, Karopapier, Farbe](#9-darstellung-raster-karopapier-farbe)
10. [Export und Druckbogen: maßstabsgetreu für Word, LaTeX und Papier](#10-export-und-druckbogen-maßstabsgetreu-für-word-latex-und-papier)
11. [Drei Arbeitsabläufe aus der Praxis](#11-drei-arbeitsabläufe-aus-der-praxis)
12. [Einsatz im Unterricht nach Jahrgangsstufe](#12-einsatz-im-unterricht-nach-jahrgangsstufe)
13. [Typische Schülerfehler und Fehlvorstellungen](#13-typische-schülerfehler-und-fehlvorstellungen)
14. [Tipps aus dem Betrieb](#14-tipps-aus-dem-betrieb)
15. [Fehlerbehebung](#15-fehlerbehebung)
16. [Datenschutz und Offlinebetrieb](#16-datenschutz-und-offlinebetrieb)
17. [Annahmen, Lücken und offene Fragen](#17-annahmen-lücken-und-offene-fragen)
- [Anhang A: Vorlagenübersicht](#anhang-a-vorlagenübersicht)
- [Anhang B: Checkliste vor der Stunde](#anhang-b-checkliste-vor-der-stunde)
- [Anhang C: Kurzreferenz Eingabe und Tastenkürzel](#anhang-c-kurzreferenz-eingabe-und-tastenkürzel)
- [Anhang D: Stundenentwürfe](#anhang-d-stundenentwürfe)
- [Anhang E: Hinweise für Fachschaft und Schul-IT](#anhang-e-hinweise-für-fachschaft-und-schul-it)

---

## 1 Überblick: Was Plotoria ist und was nicht

Plotoria ist ein Funktionsplotter für Lehrkräfte. Man gibt Funktionen ein, gestaltet den Graphen (Beschriftungen, Punkte, Pfeile, Definitionsbereiche, Raster) und exportiert ihn **in exakter Größe** für Word, LaTeX oder den Druck. Es läuft im Browser, ohne Anmeldung, ohne Server und nach dem ersten Öffnen auch ohne Internet.

![Plotoria mit zwei Funktionsgraphen, einem Punkt, der Funktionsliste und der Werkzeugleiste](images/handreichung/02-oberflaeche.png)

### Was Plotoria für den Unterricht leistet

| Bereich | Was Plotoria kann |
|---|---|
| Funktionen | Terme, abschnittsweise Definitionen, Funktionsscharen, Parameter mit Schiebereglern, Ableitungen, Stammfunktion, Umkehrfunktion |
| Analysis | Nullstellen, Extrema, Wendepunkte, Asymptoten, Tangente und Normale, Integral, Riemann-Summen, Kurvendiskussion als Text |
| Aufgaben | Bibliothek mit 77 Vorlagen für Jahrgangsstufe 8 bis 13, Graph-Generator, Skizzieren und Prüfen, Lückentabellen |
| Stochastik | Binomial- und Normalverteilung mit markiertem Bereich und Tabelle |
| Export | PNG (300 dpi), SVG, TikZ, PDF; „1 Einheit = 1 cm“ oder feste Größe in cm; Druckbogen DIN A4 |
| Bedienung | Hell- und Dunkelmodus, Touch und Stift, Tabs, Rückgängig, Teilen per Link, als App installierbar |

Drei Gründe, warum sich das im Alltag lohnt:

- **Maßstabstreue.** Der Graph kommt in der Größe aufs Blatt, die man festlegt. Wer „1 Einheit = 1 cm“ wählt, bekommt ein Bild, das im Heft und auf dem Arbeitsblatt stimmt.
- **Eine Quelle, mehrere Blätter.** Aus demselben Graphen entstehen Aufgabenblatt und Lösungsblatt: Die Lösung lässt sich verbergen und im Export gezielt einblenden.
- **Rückwärts denken.** Der Graph-Generator bestimmt aus Vorgaben (Nullstellen, Extrema, Wendepunkt …) den Funktionsterm. So entstehen Steckbriefaufgaben mit sauberen Zahlen.

### Grenzen (bitte im Unterricht ansprechen)

- **Plotoria rechnet numerisch und zeichnet in einem Fenster.** Was außerhalb des sichtbaren Bereichs liegt, sieht man nicht. Die Kurvendiskussion als Text wird im gewählten Bereich bestimmt und muss vor dem Austeilen kurz geprüft werden.
- **Plotoria ersetzt das Rechnen nicht.** Es zeigt, wo ein Ergebnis liegen muss. Ob ein Rechenweg stimmt, beurteilt die Lehrkraft.
- **Plotoria ist kein Computer-Algebra-System und kein Prüfungswerkzeug.** Für Prüfungssituationen mit Hilfsmitteln gelten die Vorgaben der Schule.
- **Es bewertet nichts und speichert keine Schülerergebnisse.** Alles bleibt auf dem Gerät.

---

## 2 Schnellstart in fünf Minuten

**Adresse:** <https://tjrschmidbauer.github.io/Plotoria/>. Nach dem ersten Öffnen funktioniert Plotoria auch ohne Internet. Chrome und Edge bieten in der Adressleiste das Installieren als App an, Safari unter „Teilen › Zum Home-Bildschirm“.

![Startabfrage: Speichern erlauben oder ablehnen](images/handreichung/01-start.png)

**Beim Start fragt Plotoria, ob es lokal speichern darf** (Arbeitsstand, Druckbogen, eigene Vorlagen, Dateien für den Offline-Betrieb). Das gilt bei jedem Start neu. Für Vorbereitung am eigenen Rechner ist „Speichern erlauben“ praktisch, am Schulrechner oder Gemeinschaftsgerät „Ablehnen“ (dann nur Projektdatei sichern, siehe Kapitel 16).

### In drei Schritten zur Prüfungsgrafik

1. **Funktion eingeben.** Rechts oben `f(x) = 0.5x^2 - 2` eintippen und Enter drücken. Oder oben **Vorlagen** wählen (Aufgabenbibliothek nach Jahrgangsstufe).
2. **Gestalten.** Beschriftungen, Punkte, Raster und Achsen anpassen (Kapitel 3 und 9).
3. **Exportieren.** Oben rechts **Exportieren**, Maßstab „1 Einheit = 1 cm“, dann **PNG** für Word oder **Zum Druckbogen** für ein fertiges Blatt.

> **Tipp zum Einstieg.** Einmal die Vorlage „Gerade y = mx + t“ öffnen und die Regler für m und t bewegen. Das zeigt in einer Minute, wie Plotoria mit Parametern arbeitet.

---

## 3 Die Oberfläche im Überblick

**Oben** liegen Titelfeld, Tabs, **Vorlagen**, Öffnen und Sichern, Rückgängig und Wiederholen, der Schalter **RAD/DEG**, die Hilfe und **Exportieren**. **Links** ist die Zeichenfläche, **unten** schwebt die Werkzeugkapsel, **rechts** stehen drei Reiter.

### Die drei Reiter

| Reiter | Wofür |
|---|---|
| **Algebra** | Eingabezeile, Parameter, Funktionsliste, Punkte und Beschriftungen, Verteilungen |
| **Daten** | Wertetabelle mit Lücken, Wahrscheinlichkeitsverteilungen, Messwerte und Regression |
| **Darstellung** | Fenster, Achsen, Raster (Koordinaten, Karopapier, ohne), Stil (Farbthema, Schwarz-Weiß, Schriftgröße) |

### Werkzeuge (schwebende Kapsel unten)

| Werkzeug | Taste | Funktion |
|---|---|---|
| Verschieben | `V` | Ansicht ziehen, mit Mausrad zoomen, Objekte und Beschriftungen ziehen |
| Punkt | `P` | Klick setzt einen Punkt, rastet am Raster und auf Graphen ein |
| Text | `T` | Klick öffnet ein Textfeld, `G_1` wird tiefgestellt |
| Pfeil | `A` | Von Start nach Ziel ziehen |
| Bereich | `B` | Ausschnitt aufziehen, der Export nutzt ihn |
| Tangente | `N` | Tangente, Normale und Steigungsdreieck, Klick hält fest |
| Skizze | `S` | Freihand zeichnen mit Maus, Stift oder Finger |

Mit gedrückter **Alt**-Taste wird nicht eingerastet. **Entf** löscht das Ausgewählte, **Esc** beendet jedes Werkzeug. Die Tastenkürzel stehen gesammelt in Anhang C.

### Einstellungen einer Funktion

Ein Klick auf **›** neben einer Funktion öffnet ihre Einstellungen:

![Einstellungen einer Funktion: Beschriftung, Linie, Definitionsbereich, Stammfunktion, Lösung verbergen, Asymptoten](images/handreichung/06a-funktionseinstellungen.png)

- **Beschriftung:** `G_f` · **Term** (zum Beispiel „f(x) = x² − 2“) · **Text** (eigener Text, etwa „A“ für Zuordnungsaufgaben) · **Aus**
- **Linie:** Stärke und Strichart (durchgezogen, gestrichelt, gepunktet)
- **Definiert:** Grenzen des Definitionsbereichs. Das Kästchen „○“ schließt die Grenze aus (offener Randpunkt).
- **Stammfunktion anzeigen:** zeichnet F gestrichelt, unter „Konstante C“ auch mehrere Werte als Schar
- **Als Lösung verbergen:** der Graph bleibt unsichtbar, bis **Lösung zeigen** gewählt wird
- **Asymptoten anzeigen:** senkrecht, waagrecht und schief, mit Gleichung
- **Umkehrfunktion** und **Kurvendiskussion** als Knöpfe
- Ein Klick auf den Term bearbeitet ihn direkt, der Farbpunkt ändert die Farbe.

### Tabs

Zwischen Titel und Vorlagen stehen die geöffneten Graphen. **+** legt einen neuen Tab an, ein Klick wechselt, **×** (oder Mittelklick) schließt, der Hinweis unten bietet **Wiederherstellen** an. Jeder Tab hat seinen eigenen Rückgängig-Verlauf, der **Druckbogen gilt für alle Tabs**. So entsteht ein Arbeitsblatt aus mehreren Graphen.

---

## 4 Eingabe: Terme, Definitionsbereiche, Scharen, Parameter

Die Eingabezeile versteht die Schreibweise, die im Unterricht üblich ist. Das Malzeichen darf fehlen, das Dezimalkomma geht.

| Eingabe | Bedeutung |
|---|---|
| `x^2 - 4`, `2x(x+1)`, `0,5x` | Terme |
| `f(x) = sin(x)` | Funktion mit Namen |
| `f(x) = x^2 für 0 ≤ x < 3` | Definitionsbereich (auch `x^2, x > 1` oder `x^2; x ∈ [0; 3[`) |
| `f(x) = x^2 für x < 1; 2x - 1 für x ≥ 1` | abschnittsweise definiert (auch mit `sonst`) |
| `f_a(x) = a*x^2 für a = 1, 2, 3` | Funktionsschar |
| `f'`, `f''` | Ableitung von f, wird bei Änderungen an f mitgeführt |
| `g(x) = f(x - 2) + 1` | Funktionsverweis |
| `A(2|3)`, `P(1|f(1))` | Punkt |
| `x = 2` | senkrechte Gerade |
| `a*x^2 + b` | unbekannte Buchstaben werden Parameter mit Schieberegler |
| `X ~ B(20; 0,3); P(X ≤ 4)` | Binomialverteilung mit markiertem Bereich |
| `sqrt`, `|x|`, `ln`, `lg`, `log(b, x)`, `root(x, n)`, `pi`, `e`, `30°` | Funktionen und Konstanten |

Fehler werden unter dem Eingabefeld erklärt, darunter erscheint eine Formelvorschau.

> **Wichtig: Komma.** Ein Komma zwischen zwei Ziffern ist immer ein Dezimalkomma. Argumente deshalb mit Komma **und Leerzeichen** trennen: `log(2, 8)`.

### Abschnittsweise definierte Funktionen

Die Abschnitte werden mit `;` getrennt, jeder mit `für` und Bedingung. An einer **Sprungstelle** zeichnet Plotoria den eingeschlossenen Randpunkt gefüllt (●) und den ausgeschlossenen offen (○). Bei stetigen Übergängen entfallen die Punkte. Die Ableitung `f'` wird abschnittsweise gebildet. Das ist für Jahrgangsstufe 11 („Spezielle Eigenschaften von Funktionen“) ein guter Anlass, Stetigkeit und Sprungstellen sichtbar zu machen.

### Funktionsscharen und Parameter

`f_a(x) = a*x^2 - 2 für a = 0.5; 1; 2` zeichnet für jeden Wert eine Kurve in einer Abstufung der Farbe und schreibt „a = 1“ daneben. Die Beschriftung **Term** zeigt den Term mit eingesetztem Wert.

Taucht ein unbekannter Buchstabe auf (`m*x + t`), legt Plotoria ihn als **Parameter mit Schieberegler** an. Unter **Parameter › Hinzufügen** lassen sich Name, Wert und Bereich auch gezielt festlegen. Ein Parameter kann animiert werden. Der Scharparameter bekommt keinen Schieberegler.

---

## 5 Analysis: Kurvendiskussion, Tangente, Integral

### Kurvendiskussion als Text

**Funktion › Kurvendiskussion** öffnet ein Fenster mit Vorschau. Gewählt werden der Bereich und die Inhalte: Definitionsbereich, Symmetrie, Nullstellen, Schnittpunkt mit der y-Achse, Ableitungen, Extrem- und Wendepunkte (Terrassenpunkte werden markiert), Monotonie, Krümmung, Grenzverhalten und Asymptoten. Jeder Block lässt sich einzeln abschalten.

![Kurvendiskussion von f(x) = x³/3 − x als Text mit exakten Werten](images/handreichung/06-kurvendiskussion.png)

- **Ränder als ±∞** schreibt Intervalle wie ]−∞; −1], sinnvoll, wenn der Graph über den Bereich hinaus gleich weiterläuft.
- **Exakte Werte** zeigt √3, 1 − √2, π/2 statt Dezimalzahlen, sonst wird auf zwei Dezimalen gerundet (mit Hinweis).
- Ausgabe: **Für Word kopieren**, **LaTeX kopieren** (mit `itemize`, benötigt `amsmath` und `amssymb`) oder **Zum Druckbogen**.

> **Hinweis zur Verlässlichkeit.** Die Werte werden numerisch im gewählten Bereich bestimmt. Vor dem Austeilen kurz gegenprüfen, besonders bei Funktionen mit vielen Nullstellen, Polstellen oder bei sehr großen und sehr kleinen Werten.

### Tangente, Normale, Steigungsdreieck

Das Tangenten-Werkzeug (`N`) legt Tangente, Normale und Steigungsdreieck an einen Punkt des Graphen, ein Klick hält die Lage fest. Für den Einstieg in die Ableitung (Sekante wird Tangente) gibt es die Vorlage „Sekante und Tangente“.

### Integral, Ober- und Untersumme

Das ∫-Symbol neben einer Funktion zeigt die Fläche zwischen a und b, die Grenzen werden mit der Maus gezogen. Oben lässt sich auf **Untersumme**, **Obersumme** oder **Mitte** umschalten und die Zahl der Rechtecke mit − und + einstellen. Angezeigt werden zum Beispiel U₈ und der Integralwert. Das trägt den Grenzübergang von Ober- und Untersumme zum bestimmten Integral (Jahrgangsstufe 13).

### Stammfunktion, Umkehrfunktion, Hilfslinien

- **Stammfunktion** F mit wählbarer Konstante C, auch als Schar. Gibt es keinen geschlossenen Term (zum Beispiel bei e^(−x²)), rechnet Plotoria numerisch.
- **Umkehrfunktion** per Klick: Spiegelung an y = x mit Winkelhalbierender. Ist f im sichtbaren Bereich nicht streng monoton, weist Plotoria darauf hin, denn das Spiegelbild ist dann kein Funktionsgraph.
- **Hilfslinien zum Ablesen:** Bei einem Punkt (Reiter Algebra, **›** neben dem Punkt) führen gestrichelte Lote zur x- und y-Achse.

---

## 6 Aufgabenbibliothek und Graph-Generator

### Die Aufgabenbibliothek

Oben **Vorlagen** öffnet 77 Aufgabenformate, geordnet nach **Jahrgangsstufe 8 bis 13** und Lernbereich des LehrplanPLUS Gymnasium Bayern, mit Suche und Stufenfilter. Formate, die in jeder Stufe passen (Graphen zuordnen, Graph ablesen, Punkte ablesen, Wertetabelle ausfüllen, Graph skizzieren und prüfen), stehen zusätzlich unter **Allgemein**. Vorlagen mit dem Etikett **mit Lösung** enthalten einen verborgenen Lösungsgraphen. Die vollständige Liste steht in Anhang A.

![Aufgabenbibliothek mit Suche, Stufenfilter, Graph-Generator und Aufgabenformaten](images/handreichung/03-bibliothek.png)

| Stufe | Vorlagen | Lernbereiche (Auswahl) |
|---|---|---|
| Allgemein | 5 | Arbeitsblatt, Skizzieren und Prüfen, Messwerte |
| 8 | 12 | Lineare Funktionen, lineare Gleichungssysteme, gebrochen-rationale Funktionen |
| 9 | 12 | Quadratische Funktionen und Gleichungen, Quadratwurzeln, Potenzfunktionen |
| 10 | 15 | Exponentielles Wachstum und Logarithmus, Sinus und Kosinus, ganzrationale Funktionen |
| 11 | 12 | Spezielle Eigenschaften von Funktionen, gebrochen-rationale Funktionen, Differentialrechnung |
| 12 | 11 | Untersuchung von Funktionen, Binomialverteilung, einseitiger Signifikanztest |
| 13 | 10 | Flächeninhalt und bestimmtes Integral, Normalverteilung |

Der Schalter **In neuem Tab öffnen** bewahrt den aktuellen Graphen. Ohne ihn ersetzt die Vorlage die Zeichnung, `Strg + Z` holt sie zurück.

### Graph-Generator: Kurvendiskussion rückwärts

Im Vorlagen-Fenster oben öffnet der **Graph-Generator** („Kurvendiskussion rückwärts“). Er löst Steckbriefaufgaben exakt, prüft die Vorgaben und schlägt schöne Varianten vor.

![Graph-Generator: Vorgaben links, Graph, Term und Prüfliste rechts](images/handreichung/04-generator.png)

1. **Funktionstyp** wählen: Gerade, Parabel, Ganzrational (Grad automatisch oder fest, Symmetrie), Gebrochen-rational, Exponential oder Sinus/Kosinus.
2. **Vorgaben** hinzufügen: Nullstelle (einfach, doppelt, dreifach), Hochpunkt, Tiefpunkt, Wendepunkt, Terrassenpunkt, Punkt, Steigung, Polstelle, Definitionslücke. Bei Extrem- und Wendepunkten darf y leer bleiben. Brüche wie `3/2` sind erlaubt, beim Sinus auch `pi/2`.
3. Plotoria zeigt **Term** (auch faktorisiert), Vorschau und eine **Prüfliste**: ✓ erfüllt, ⚠ zum Beispiel „ist ein Tiefpunkt“. Darunter stehen weitere Kennpunkte, die dabei entstehen.
4. Legen die Vorgaben die Funktion nicht ganz fest, wählt Plotoria die Lösung mit den schönsten Kennpunkten. Der Regler **Freie Wahl** ändert sie.
5. **Schöne Aufgabe würfeln** füllt die Vorgaben mit glatten Werten.
6. **Übernehmen** in einen neuen Tab, den aktuellen Tab oder zusätzlich zum aktuellen Graphen, mit Punkten N, H, T, W, exakten Koordinaten, Asymptoten und auf Wunsch Karopapier.

> **Tipp für Schulaufgaben.** Zuerst würfeln, dann die Vorgaben so lange anpassen, bis der Term glatte Koeffizienten hat. Das Ergebnis als Lösung verbergen, die Vorgaben als Aufgabentext ins Blatt schreiben, die Kurvendiskussion als Text zum Erwartungshorizont legen.

### Eigene Vorlagen

Im Vorlagen-Fenster einen Namen eingeben und **Aktuellen Stand sichern**. Ein Klick auf die Karte lädt die Vorlage, das Papierkorb-Symbol löscht sie. **Als Datei sichern** schreibt alle eigenen Vorlagen in eine Datei, die Kolleginnen und Kollegen mit **Aus Datei laden** übernehmen. So lässt sich in der Fachschaft ein gemeinsamer Aufgabenfundus tauschen. Im Browser bleiben eigene Vorlagen nur gespeichert, wenn beim Start „Speichern erlauben“ gewählt wurde.

---

## 7 Skizzieren und prüfen

So entsteht eine Aufgabe wie „Skizziere den Graphen von f′“, am Beamer, am Tablet oder am interaktiven Whiteboard. Am schnellsten geht es mit der Vorlage **Graph skizzieren und prüfen** (unter Allgemein) oder **Ableitungsgraph skizzieren**. Beim ersten Wählen des Stifts erklärt eine Karte die Schritte, der **?**-Knopf in der Stiftleiste öffnet die Hilfe.

1. **Lösung festlegen:** f eingeben, `f'` anlegen und bei f′ unter **›** **Als Lösung verbergen** einschalten.
2. **Skizzieren:** mit dem Stift-Werkzeug (`S`) mit Maus, Stift oder Finger in das Koordinatensystem zeichnen. Es gibt drei Stiftfarben, den letzten Strich entfernen und alles löschen.
3. **Prüfen:** **Lösung zeigen** (oben rechts oder Taste `L`). Der Lösungsgraph erscheint mit einem grünen **Toleranzschlauch**. Teile der Skizze im Schlauch werden grün, außerhalb rot.

![Skizze einer Schülerin im Toleranzschlauch um den Graphen von f′](images/handreichung/09b-skizze-loesung.png)

Plotoria zeigt dazu, wie viel Prozent der Skizze im Schlauch liegen und welcher Anteil des Lösungsgraphen nachgezeichnet wurde. Skizzen werden mit dem Projekt gespeichert, mit `Strg + Z` rückgängig gemacht und lassen sich im Export ein- oder ausschalten.

> **Didaktischer Wert.** Der Schlauch ist eine Rückmeldung, kein Urteil. Er zeigt, *wo* die Skizze von der Lösung abweicht, nicht *warum*. Das Warum (Vorzeichen der Steigung, Nullstellen von f′ an den Extrema) gehört ins Unterrichtsgespräch. Die Vorlage „Graph von f aus f′ skizzieren“ dreht die Richtung um.

---

## 8 Wertetabellen, Stochastik und Messwerte

Der Reiter **Daten** bündelt alles, was keine Funktion im engeren Sinn ist.

### Wertetabelle mit Lücken

![Wertetabelle quer, Lücken zufällig, Export für Word, LaTeX, CSV und Druckbogen](images/handreichung/07-wertetabelle.png)

- Bereich und Schrittweite wählen, Ausrichtung **quer** (wie im Schulbuch) oder **hoch**.
- **Lücken:** Ein Klick auf eine Zelle leert sie. „Alle“, „Zufällig“ und „Keine“ wirken auf alle Zellen. Ideal für „Fülle die Wertetabelle aus“.
- Export: **Für Word kopieren** (fertige Tabelle mit Rahmen), **LaTeX**, **CSV**, **Zum Druckbogen**.

### Wahrscheinlichkeitsverteilungen

**Binomialverteilung B(n; p)** erscheint als Histogramm, **Normalverteilung N(μ; σ)** als Glockenkurve. Die Eingabe geht im Reiter Daten oder in der Eingabezeile (`X ~ B(20; 0,3)`, `X ~ N(100; 15)`).

![Binomialverteilung B(20; 0,3) mit markiertem Bereich P(X ≤ 4)](images/handreichung/08-stochastik.png)

- In der Algebra-Liste unter **Verteilungen** lassen sich n, p beziehungsweise μ, σ ändern und ein **Bereich markieren**: beide Grenzen für P(a ≤ X ≤ b), nur „bis“ für P(X ≤ b), nur „von“ für P(X ≥ a). Plotoria färbt Säulen oder Fläche und schreibt die Wahrscheinlichkeit darüber.
- **μ und μ ± σ markieren**. Bei der Binomialverteilung lässt sich die **Normalverteilung darüberlegen** (Näherung mit μ = n·p und σ = √(n·p·(1 − p))).
- Mit der Maus über einer Säule zeigt Plotoria P(X = k) und P(X ≤ k).
- **Tabelle für Word** oder **zum Druckbogen**: k, P(X = k) und P(X ≤ k), wie im Tafelwerk.

### Messwerte und Regression

1. Wertepaare einfügen, je Zeile `x;y`, direkt aus Excel kopiert.
2. **Als Messreihe übernehmen**, die Ansicht passt sich an.
3. In der Algebra-Liste bei der Messreihe **›** und Regressionsart wählen (linear, quadratisch, kubisch, exponentiell, Potenz), dann **Ausgleichskurve**. Das Bestimmtheitsmaß R² wird angezeigt.

Das passt zu Physik und Mathematik gleichermaßen, zum Beispiel für Halbwertszeit, Abkühlung oder Proportionalität.

---

## 9 Darstellung: Raster, Karopapier, Farbe

Im Reiter **Darstellung** stellt man ein, wie der Graph aussieht.

![Karopapier mit festem Maßstab: 1 Einheit = 2 Kästchen = 1 cm](images/handreichung/10-karopapier.png)

- **Fenster:** x- und y-Bereich. „Gleiche Einheiten“ hält das Seitenverhältnis 1:1.
- **Achsen:** Titel (zum Beispiel „t in s“), **Schritt** (`2` oder `pi/2`), Zahlen als **Dezimal**, **Brüche** oder **Vielfache von π**, Rasterlinien je Schritt.
- **Raster:** Koordinaten · **Karopapier** · ohne. Karopapier ist wie im Schulheft: Ein Kästchen ist auf Papier immer 5 mm groß. Unter **Maßstab** wählt man, wie viele Kästchen von 0 bis 1 reichen: 1 Kästchen (0,5 cm), 2 Kästchen (1 cm, Standard) oder 4 Kästchen (2 cm). „In Druckgröße anzeigen“ stellt die Größe nach dem Zoomen wieder her.
- **Stil:** Farbthema (Automatisch, Hell, **Projektor**, Dunkel), **Schwarz-Weiß**, Schriftgröße, Linienstärken, Farben.
- **Exakte Werte:** Kurvendiskussion, Tangente und Integral zeigen √2, π/2, 1/3 statt Dezimalzahlen.

> **Welche Darstellung wofür?** Beamer im hellen Raum: Farbthema **Projektor** und größere Schrift. Arbeitsblatt zum Kopieren: **Schwarz-Weiß** (Graphen werden durch Strichart unterschieden, Flächen schraffiert). Hefteintrag und Schulaufgabe: **Karopapier** mit festem Maßstab. Ansicht am eigenen Bildschirm im Dunkeln: Dunkelmodus (folgt standardmäßig den Systemeinstellungen).

---

## 10 Export und Druckbogen: maßstabsgetreu für Word, LaTeX und Papier

**Exportieren** oben rechts (oder `Strg + E`) öffnet den Export mit Vorschau.

![Export mit Vorschau: Format, Maßstab, Bereich, Auflösung und Inhalt](images/handreichung/05-export.png)

| Einstellung | Möglichkeiten |
|---|---|
| **Format** | PNG · SVG · TikZ · PDF (über den Druckbogen) |
| **Größe** | *Maßstab* („1 Einheit x = 1 cm“, x und y getrennt) oder *Breite × Höhe* in cm. Bei Karopapier ist der Maßstab fest. |
| **Bereich** | aktuelle Ansicht oder die mit dem Bereich-Werkzeug gewählte Auswahl |
| **Auflösung (PNG)** | 300 dpi für den Druck. Die Größe ist im Bild gespeichert, Word und LibreOffice fügen es in der richtigen Größe ein. |
| **Inhalt** | Titel, Beschriftungen, Kurvendiskussion, Schwarz-Weiß, weißer Hintergrund, Wasserzeichen, **Lösungen einblenden**, Skizzen, leeres Koordinatensystem |

**Kopieren** legt das Bild (oder bei TikZ den Code) in die Zwischenablage. Das Kopier-Symbol in der Werkzeugkapsel kopiert schnell die aktuelle Ansicht.

### Aufgabenblatt und Lösungsblatt aus einem Graphen

Graphen, die als Lösung verborgen sind, bleiben im Export unsichtbar. Für das Lösungsblatt **Lösungen einblenden** einschalten und erneut zum Druckbogen hinzufügen. **Skizzen** lassen sich getrennt ein- oder ausschalten.

### Mehrere Koordinatensysteme auf einem Blatt

Im Export unter „Inhalt“ **Leeres Koordinatensystem** einschalten: nur Achsen und Raster der aktuellen Ansicht. Schneller im Druckbogen: **Leeres Koordinatensystem daneben** setzt ein leeres Raster in gleicher Größe neben die letzte Grafik, ideal für „Skizziere den Graphen von f′“. Mit **⇥** neben einer Grafik steht sie rechts neben der vorigen, wenn beide zusammen auf die Seitenbreite (17,4 cm) passen.

### Druckbogen (DIN A4) und PDF

![Druckbogen: Kopfzeile Name / Klasse / Datum, Grafik mit Abbildungsnummer](images/handreichung/11-druckbogen.png)

1. Im Export **Zum Druckbogen** wählen (beliebig oft, auch Wertetabellen und Kurvendiskussionen).
2. **Druckbogen öffnen** (`Strg + P`): Reihenfolge ändern, Bildunterschriften eingeben, Kopfzeile „Name / Klasse / Datum“ und Überschrift festlegen.
3. **Drucken / PDF**. Im Druckdialog „Als PDF sichern“ wählen und die Skalierung auf **100 %** lassen, dann stimmen die Zentimeter.

### TikZ für LaTeX

Der TikZ-Code übernimmt Maßstab (`x=1cm, y=1cm`), Farben, Parameterwerte, Definitionsbereiche, Punkte, Texte, Pfeile, Messwerte, Verteilungen und Skizzen. Benötigt wird `\usepackage{pgfplots}`. Vorhandener pgfplots-Code lässt sich im Export unter „TikZ-Code importieren“ einlesen.

> **Maßstab im Ausdruck prüfen.** Vor dem ersten Einsatz ein Blatt mit „1 Einheit = 1 cm“ drucken und mit dem Lineal nachmessen. Fehler entstehen fast immer durch eine Skalierung im Druckdialog („An Seite anpassen“ statt 100 %).

---

## 11 Drei Arbeitsabläufe aus der Praxis

### 11.1 Schulaufgabe mit Erwartungshorizont

*Ziel: Aufgabenblatt und Lösungsblatt aus denselben Graphen.*

1. Funktion eingeben oder mit dem **Graph-Generator** erzeugen. Karopapier wählen, Maßstab „2 Kästchen = 1 cm“.
2. Bei der Lösung unter **›** **Als Lösung verbergen** einschalten. Bei „Skizziere f′“ die Ableitung `f'` anlegen und verbergen.
3. Exportieren, **Zum Druckbogen**. Beim Aufgabenblatt: **Leeres Koordinatensystem daneben** für Skizzen.
4. Für das Lösungsblatt **Lösungen einblenden** einschalten und erneut zum Druckbogen hinzufügen. Die **Kurvendiskussion als Text** liefert den Erwartungshorizont gleich mit.
5. Druckbogen als PDF sichern (100 %), Maßstab mit dem Lineal prüfen, Projekt als `.plotoria`-Datei ins Aufgabenarchiv.

### 11.2 Beamer-Stunde

*Ziel: Ein Graph live am Beamer, mit Schülerfragen.*

1. **Vorher.** Je Teilaufgabe einen Tab anlegen (Reihenfolge der Stunde), Farbthema **Projektor**, Schrift größer. Projekt als `.plotoria`-Datei sichern, damit der Stand auch auf dem Schulrechner verfügbar ist.
2. **Ablauf.** Erst die Frage stellen, die Vermutung per Handzeichen oder auf Zettel sichern, dann den Graphen zeigen. Bei Parametern (Vorlage „Gerade y = mx + t“) die Regler live bewegen.
3. **Zoom.** Mit dem Mausrad oder `+`/`−` arbeiten, **Pos1** setzt die Ansicht zurück.
4. **Rückgängig** ist Ihr Freund: ändern, Wirkung zeigen, `Strg + Z`.
5. Skizzieren lassen (Kapitel 7), mit `L` auflösen.

### 11.3 Arbeitsblatt

*Ziel: Ein Blatt, auf dem die Lernenden mit dem Graphen arbeiten.*

- **Graphen zuordnen:** mehrere Graphen zeichnen, Beschriftung auf **Text** stellen (A, B, C …), die Funktionsterme separat ins Blatt schreiben.
- **Ablesen:** Graph auf Karopapier, Punkte mit **Hilfslinien** zur Achse.
- **Wertetabelle ausfüllen:** Tabelle mit Lücken (Kapitel 8) zum Druckbogen.
- **Kopiertauglich:** vor dem Export **Schwarz-Weiß** einschalten.

Plotoria liefert Grafiken, das Layout des Blattes bleibt bei Ihnen: Bild als PNG (300 dpi, richtige Größe) in Word oder Impress einfügen oder als TikZ in LaTeX.

---

## 12 Einsatz im Unterricht nach Jahrgangsstufe

Die Zuordnung folgt den Lernbereichen, nach denen die Aufgabenbibliothek geordnet ist (LehrplanPLUS Gymnasium Bayern, Mathematik, G9). Die Kompetenzerwartungen im Wortlaut bitte vor dem Einsatz gegenlesen. Die Vorlagen heißen so, wie sie in der Bibliothek stehen (Anhang A).

### 12.1 Jahrgangsstufe 8

**Lineare Funktionen, lineare Gleichungssysteme, gebrochen-rationale Funktionen (Proportionalität).**

- **Einsatz:** „Gerade y = mx + t“ (Regler für m und t), „Steigungsdreieck“, „Geraden zuordnen“, „Gleichungssystem graphisch lösen“, „Parallele Geraden“.
- **Idee:** Karopapier mit 2 Kästchen je Einheit. Erst die Geradengleichung zu einem Graphen bestimmen lassen, dann mit dem Regler prüfen, ob m und t stimmen.
- **Stolperstein:** Steigung und y-Achsenabschnitt vertauschen. Direkte und indirekte Proportionalität am Graphen unterscheiden (Gerade durch den Ursprung gegen Hyperbel).

### 12.2 Jahrgangsstufe 9

**Quadratische Funktionen und Gleichungen, Quadratwurzeln, Potenzfunktionen.**

- **Einsatz:** „Verschobene Normalparabeln“, „Parabel mit Parametern“, „Gestreckt, gestaucht, gespiegelt“, „Wurfparabel (Sachaufgabe)“, „Anzahl der Nullstellen“, „Parabel und Gerade“, „Gerade und ungerade Exponenten“.
- **Idee:** Scheitelform live am Beamer variieren und die Auswirkung vorhersagen lassen. Die Anzahl der Nullstellen über die Lage der Parabel begründen.
- **Stolperstein:** Vorzeichen bei der Verschiebung (`(x − 2)²` verschiebt nach rechts). Wurzelfunktion als Umkehrfunktion nur auf dem passenden Bereich.

### 12.3 Jahrgangsstufe 10

**Exponentielles Wachstum und Logarithmus, Sinus und Kosinus, ganzrationale Funktionen.**

- **Einsatz:** „Exponentialfunktion a · b^x“, „Halbwertszeit“, „Exponentialgleichung graphisch lösen“, „Allgemeine Sinusfunktion“, „Periode bestimmen“, „Nullstellen aus Linearfaktoren“, „Verhalten im Unendlichen“, „Graphen zuordnen“.
- **Idee:** Messwerte (Abkühlung, Zerfall) eingeben und die Regression mit der Aufgabenvorlage vergleichen. Bei Sinus Gradmaß und Bogenmaß mit dem Schalter **RAD/DEG** nebeneinander zeigen.
- **Stolperstein:** RAD/DEG falsch gestellt. Verschiebung und Streckung bei der allgemeinen Sinusfunktion verwechseln.

### 12.4 Jahrgangsstufe 11

**Spezielle Eigenschaften von Funktionen, gebrochen-rationale Funktionen, Differentialrechnung.**

- **Einsatz:** „Graph verschieben und strecken“, „Funktionsschar“, „Abschnittsweise definiert“, „Polstelle und waagrechte Asymptote“, „Sekante und Tangente“, „Ableitungsgraph skizzieren“, „Graph von f aus f′ skizzieren“, „Monotonie und Ableitung“, „Krümmung und Wendepunkt“, „Kurvendiskussion“.
- **Idee:** Sekante wird Tangente (Vorlage), danach der Ableitungsgraph zum Skizzieren und Prüfen (Kapitel 7).
- **Stolperstein:** Ableitungsgraph „parallel“ zum Graphen von f zeichnen. Terrassenpunkt als Extremum lesen.

### 12.5 Jahrgangsstufe 12

**Untersuchung von Funktionen, Binomialverteilung, einseitiger Signifikanztest.**

- **Einsatz:** „e-Funktion und ln“, „Zusammengesetzte Funktion“, „Abkühlung (Sachaufgabe)“, „Stammfunktionen“, „Binomialverteilung: P(X ≤ k)“, „Erwartungswert und Standardabweichung“, „Hypothesentest: Ablehnungsbereich“, „Linksseitiger Test“.
- **Idee:** Ablehnungsbereich am Histogramm sichtbar machen (`X ~ B(50; 0,5)`, Bereich „von 32“). Für die Schulaufgabe Grafik und Tabelle zum Druckbogen.
- **Stolperstein:** Ablehnungsbereich und Annahmebereich vertauschen. P(X ≤ k) und P(X < k) bei diskreten Verteilungen verwechseln.

### 12.6 Jahrgangsstufe 13

**Flächeninhalt und bestimmtes Integral, Normalverteilung.**

- **Einsatz:** „Ober- und Untersumme“, „Fläche unter dem Graphen“, „Orientierter Flächeninhalt“, „Integralfunktion“, „Änderungsrate und Bestand“, „Normalverteilung: σ-Regeln“, „Normalverteilung als Näherung“.
- **Idee:** Anzahl der Rechtecke erhöhen und U und O gegen das Integral laufen lassen. Die Normalverteilung über der Binomialverteilung als Näherung zeigen.
- **Stolperstein:** Fläche und orientierter Flächeninhalt (unterhalb der x-Achse). Integralfunktion und Stammfunktion verwechseln.

---

## 13 Typische Schülerfehler und Fehlvorstellungen

Die folgenden Punkte stützen sich auf bekannte Befunde der Mathematikdidaktik und auf das Verhalten von Plotoria, nicht auf Daten aus der eigenen Klasse.

| Fehlvorstellung | Was im Unterricht hilft |
|---|---|
| **„Der Plotter hat es gezeichnet, also stimmt es.“** Das Bild gilt als Beweis. | Einen Graphen bewusst mit zu kleinem Fenster zeigen (Nullstelle fehlt im Bild). Begründen lassen, warum das Fenster zum Term passen muss. |
| **Verzerrte Achsen.** Bei ungleichen Einheiten wirkt eine Steigung anders. | „Gleiche Einheiten“ ein- und ausschalten, Steigung 1 an der Winkelhalbierenden beurteilen lassen. |
| **Dezimalkomma gegen Trennzeichen.** `log(2,8)` wird als Zahl 2,8 gelesen. | Eingabe mit Komma **und Leerzeichen** (`log(2, 8)`). Die Fehlermeldung unter der Eingabezeile gemeinsam lesen. |
| **Gradmaß gegen Bogenmaß.** `sin(30)` ergibt nicht 0,5 im Bogenmaß. | Schalter **RAD/DEG** thematisieren, `30°` als Eingabe zeigen. |
| **Ableitungsgraph = verschobener Graph.** | Skizzieren und prüfen (Kapitel 7), die Nullstellen von f′ an die Extrema von f heften. |
| **Steigung gleich Funktionswert.** | Tangentenwerkzeug: Steigungsdreieck ablesen, f(x₀) und f′(x₀) getrennt benennen. |
| **Offener und geschlossener Randpunkt.** Sprungstellen werden nicht gelesen. | Abschnittsweise Funktion mit ●/○ zeigen, Funktionswert an der Stelle ablesen lassen. |
| **Terrassenpunkt gilt als Extremum.** | Vorlage „Kurvendiskussion“, Vorzeichenwechsel von f′ begründen. |
| **Wahrscheinlichkeit als Länge der Säule.** | Bei der Binomialverteilung die Summe der Säulen markieren und die Zahl in der Grafik lesen. |
| **Technik ersetzt den Rechenweg.** Der Term wird ohne Verständnis übernommen. | Aufgaben so stellen, dass der Plotter prüft und der Rechenweg im Heft steht. |

---

## 14 Tipps aus dem Betrieb

- **Zuordnungsaufgaben:** mehrere Graphen zeichnen, Beschriftung auf **Text** stellen (A, B, C), die Funktionsterme separat ins Blatt schreiben.
- **Erwartungshorizont:** Ableitung `f'` anlegen und **Als Lösung verbergen**. Aufgabe exportieren, dann **Lösungen einblenden** und erneut zum Druckbogen hinzufügen.
- **Skizze im Unterricht prüfen:** Vorlage „Ableitungsgraph skizzieren“ am Whiteboard, mit dem Stift skizzieren lassen, `L` drückt die Lösung auf.
- **„Skizziere f′“:** Graph von f zum Druckbogen, dann **Leeres Koordinatensystem daneben**.
- **Steigungsdreieck:** Tangentenwerkzeug auf eine Gerade klicken, oder die Vorlage „Steigungsdreieck“.
- **Kopiertauglich:** vor dem Export **Schwarz-Weiß** einschalten.
- **Projektor:** Farbthema „Projektor“ und größere Schrift im Reiter Darstellung.
- **Stand sichern:** `Strg + S` schreibt den aktuellen Tab als `.plotoria`-Datei samt Druckbogen. Eine Datei ins Fenster ziehen öffnet sie.
- **Teilen:** Das Symbol unten in der Kapsel kopiert einen Link mit der kompletten Zeichnung.
- **Hilfe:** `?` öffnet die Hilfe und alle Tastenkürzel.

---

## 15 Fehlerbehebung

| Problem | Ursache und Lösung |
|---|---|
| **Die Seite lädt nicht** | Adresse prüfen (<https://tjrschmidbauer.github.io/Plotoria/>). Das Schulnetz kann GitHub Pages blockieren: dann einmal zu Hause laden und installieren oder die IT bitten, die Adresse freizugeben. |
| **Ohne Internet nicht verfügbar** | Der Offline-Modus braucht einmal Internet und die Zustimmung „Speichern erlauben“ beim Start. Er funktioniert nur über http oder https, nicht beim Öffnen der Datei aus dem Ordner. Vor der Stunde einmal im Flugmodus testen. |
| **Alter Stand trotz Update** | Der Offline-Cache wird beim Update ersetzt, braucht aber einen Neustart. Tab schließen, neu öffnen (bei Bedarf zweimal). Sonst in den Browser-Einstellungen die Websitedaten für die Adresse löschen. Vorher Projekte als Datei sichern. |
| **Arbeitsstand weg nach dem Schließen** | Ohne „Speichern erlauben“ wird nichts gespeichert. Mit `Strg + S` als `.plotoria`-Datei sichern. Safari kann Websitedaten nach längerer Nichtnutzung löschen. |
| **Graph-Generator öffnet sich nicht (3.1)** | Bekannter Fehler in Version 3.1: Wurde vorher etwas in die Eingabezeile getippt, bricht das Ergebnisfenster des Generators ab. Behelf: Seite neu laden und den Generator öffnen, bevor etwas eingegeben wird. Die Übernahme in die Zeichnung danach funktioniert normal. |
| **Kopieren ins Word funktioniert nicht** | Der Browser braucht Erlaubnis für die Zwischenablage (nur bei sicherer Verbindung). Dann stattdessen **PNG** sichern und einfügen. |
| **Zentimeter stimmen im Ausdruck nicht** | Im Druckdialog Skalierung **100 %** wählen, nicht „An Seite anpassen“. Mit dem Lineal gegenprüfen. |
| **Kurvendiskussion unvollständig** | Der Bereich ist numerisch und begrenzt. Bereich und „Ränder als ±∞“ anpassen und das Ergebnis vor dem Austeilen prüfen. |
| **Eingabe wird nicht verstanden** | Die Fehlermeldung unter der Eingabezeile lesen. Komma zwischen Argumenten mit Leerzeichen setzen (`log(2, 8)`). Mehrfachabschnitte mit `;` trennen. |
| **Graph nicht sichtbar** | Fenster (Reiter Darstellung) und Pos1 prüfen. Ist der Graph als Lösung verborgen, `L` drücken. |
| **Projektdatei lässt sich nicht öffnen** | Die Datei muss mit Plotoria erzeugt sein (`.plotoria`). Mit `Strg + O` öffnen oder ins Fenster ziehen. |
| **Skizze lässt sich nicht zeichnen** | Skizzenwerkzeug (`S`) einschalten und nicht im Verschieben-Modus zeichnen. Auf dem Tablet das Stiftsymbol in der Kapsel wählen. |

---

## 16 Datenschutz und Offlinebetrieb

Das ist für die Elternkommunikation und die Schulleitung nützlich.

- **Keine Cookies, kein Tracking, keine Analyse- oder Werbedienste, keine Anmeldung.**
- **Keine Daten an Dritte.** Alle Bibliotheken und Schriften liegen im Projekt. Es werden keine externen Server (CDNs, Google Fonts oder Ähnliches) aufgerufen.
- **Speichern nur mit Zustimmung.** Bei jedem Start fragt Plotoria, ob Arbeitsstand, Druckbogen, eigene Vorlagen (`localStorage`) und die App-Dateien für den Offline-Betrieb (Service-Worker-Cache) lokal im Browser gespeichert werden dürfen. Vor der Entscheidung wird nichts gelesen oder gespeichert. Bei „Ablehnen“ werden vorhandene Plotoria-Daten gelöscht und Plotoria arbeitet nur im Arbeitsspeicher.
- **Die gespeicherten Daten verlassen das Gerät nicht.** Sie lassen sich jederzeit über „Ablehnen“ beim nächsten Start oder die Browser-Einstellungen („Websitedaten löschen“) entfernen.
- **Auslieferung über GitHub Pages.** Beim Aufruf verarbeitet GitHub technisch notwendige Verbindungsdaten (zum Beispiel die IP-Adresse), dafür gelten die Datenschutzbestimmungen von GitHub.
- Impressum und Datenschutzerklärung stehen auf <https://schmidbauer.io/> und sind in der App unten verlinkt.

> **Zur Einordnung.** Diese Eigenschaften sind technische Angaben aus der Entwicklung (README, Startabfrage, Quelltext). Eine datenschutzrechtliche Bewertung durch Ihren Datenschutzbeauftragten ersetzen sie nicht.

---

## 17 Annahmen, Lücken und offene Fragen

Die Handreichung wurde aus Bedienungsanleitung, Quelltext und einem Durchlauf der laufenden Anwendung erstellt, nicht aus Unterrichtserfahrung. Bitte als Fachschaft kritisch lesen und Rückmeldungen sammeln.

### Annahmen

1. **Zielgruppe:** Lehrkräfte und Fachschaft Mathematik (und Physik für Messwerte) am bayerischen Gymnasium; Plotoria in Version 3.1.
2. **Bedienung** stammt aus der Bedienungsanleitung, dem Quelltext und einem Durchlauf in Chromium auf dem Desktop. Auf Safari, iPad und mit Stift wurde nicht getestet.
3. **Zeitangaben, Stundenentwürfe und Unterrichtsideen** sind Vorschläge und nicht erprobt.
4. **Stolpersteine** stützen sich auf bekannte Befunde der Mathematikdidaktik, nicht auf Daten aus der eigenen Klasse.
5. **Lehrplanbezug** folgt der Ordnung der Aufgabenbibliothek (LehrplanPLUS Gymnasium Bayern, Mathematik, G9). Der Wortlaut der Kompetenzerwartungen wurde nicht abgeglichen.
6. **Zahl der Vorlagen** (77, davon 5 allgemeine) stammt aus `js/library.js`.
7. **Layout:** Die gestaltete PDF-Fassung folgt dem Aufbau der Optoria-Handreichung. Farben wie in Plotoria (Apricot, Ziegelrot, Kohle, Creme), Schrift Inter.
8. **Screenshots** stammen aus der laufenden Anwendung (Chromium, 1440 × 900 Pixel, Stand 13.12.2026) und können bei neueren Versionen abweichen.

### Lücken

- **Keine fertigen Arbeitsblätter, Schulaufgaben oder Lösungsschlüssel.** Plotoria liefert Grafiken und Tabellen, die Aufgaben schreibt die Lehrkraft.
- **Jahrgangsstufen 5 bis 7** sind nicht Teil der Bibliothek, ebenso wenig Inhalte über Jahrgangsstufe 13 hinaus.
- **Geometrie, Vektorgeometrie und Kegelschnitte:** Plotoria zeichnet Graphen von Funktionen, keine geometrischen Konstruktionen.
- **Barrierearm:** Hell- und Dunkelmodus, Touch und Tastatur sind vorhanden. Eine Erprobung mit Screenreader oder mit betroffenen Schülerinnen und Schülern gab es nicht.
- **Bekannter Fehler** im Graph-Generator (Kapitel 15), noch nicht behoben.

### Noch nicht abgenommen

- Test auf iPad (Safari, Stift, Hoch- und Querformat),
- Beamer-Test bei schlechtem Beamer und im hellen Raum,
- Maßstab: reale 10-cm-Kontrollstrecke im Ausdruck, mit mehreren Druckern,
- Netzwerkmitschnitt als Beleg für „keine Fremdserver“,
- Kollegentest ohne Anleitung und Unterrichtsstunde mit Lernenden,
- Gegenprüfung der Kurvendiskussion als Text an Funktionen mit Sonderfällen.

---

## Anhang A: Vorlagenübersicht

<!-- ANHANG-A-BEGIN -->
Alle Vorlagen der Aufgabenbibliothek (Plotoria 3.1), nach Jahrgangsstufe und Lernbereich. „Lösung“ bedeutet: Die Vorlage enthält einen als Lösung verborgenen Graphen (Taste `L`). Suche und Stufenfilter stehen oben im Vorlagen-Fenster.

### Jahrgangsstufe 8 (12 Vorlagen)

| Vorlage | Lernbereich | Inhalt | Lösung |
|---|---|---|---|
| **Direkte Proportionalität** | Lineare Funktionen | Ursprungsgerade im Sachkontext: Preis in Abhängigkeit von der Menge, Wert ablesen. |  |
| **Gerade y = mx + t** | Lineare Funktionen | Steigung m und y-Achsenabschnitt t mit Schiebereglern erkunden. |  |
| **Geraden zuordnen** | Lineare Funktionen | Drei Geraden auf Karopapier mit A, B, C – Funktionsterme bestimmen lassen. |  |
| **Steigungsdreieck** | Lineare Funktionen | Gerade mit Steigungsdreieck zwischen zwei Gitterpunkten. |  |
| **Geradengleichung aufstellen** | Lineare Funktionen | Gerade durch A(−1 \| −1) und B(3 \| 1) – die Gerade ist als Lösung verborgen. | ✓ |
| **Nullstelle einer Geraden** | Lineare Funktionen | f(x) = −0,5x + 2 schneidet die x-Achse in N(4 \| 0). |  |
| **Lineare Ungleichung graphisch lösen** | Lineare Funktionen | 0,5x + 1 > −x + 4 gilt rechts vom Schnittpunkt, also für x > 2. |  |
| **Gleichungssystem graphisch lösen** | Lineare Gleichungssysteme | Zwei Geraden mit Schnittpunkt S(2 \| 2) – die Lösung des Gleichungssystems ablesen. |  |
| **Parallele Geraden** | Lineare Gleichungssysteme | Gleiche Steigung, verschiedener y-Achsenabschnitt: Gleichungssystem ohne Lösung. |  |
| **Indirekte Proportionalität** | Elementare gebrochen-rationale Funktionen | Hyperbelast y = 12/x: Anzahl der Personen und Dauer einer Arbeit, Produktgleichheit. |  |
| **Verschobene Hyperbel** | Elementare gebrochen-rationale Funktionen | f(x) = 1/(x − 2) + 1 mit senkrechter und waagrechter Asymptote. |  |
| **Hyperbel a/(x + b) + c** | Elementare gebrochen-rationale Funktionen | Einfluss der Parameter a, b und c mit Schiebereglern – Asymptoten wandern mit. |  |

### Jahrgangsstufe 9 (12 Vorlagen)

| Vorlage | Lernbereich | Inhalt | Lösung |
|---|---|---|---|
| **Graph ablesen** | Quadratische Funktionen | Parabel auf Karopapier – Werte ablesen, Scheitel bestimmen. |  |
| **Verschobene Normalparabeln** | Quadratische Funktionen | Normalparabel und drei Verschiebungen – Scheitel und Funktionsterm zuordnen. |  |
| **Parabel mit Parametern** | Quadratische Funktionen | Scheitelform f(x) = a·(x − b)² + c: Streckung und Verschiebung mit Schiebereglern. |  |
| **Gestreckt, gestaucht, gespiegelt** | Quadratische Funktionen | Schar f_a(x) = a·x² für a = −1; 0,5; 1; 2. |  |
| **Parabel durch drei Punkte** | Quadratische Funktionen | A(0 \| −1), B(2 \| −1), C(3 \| 2) – die Parabel f(x) = x² − 2x − 1 ist als Lösung verborgen. | ✓ |
| **Wurfparabel (Sachaufgabe)** | Quadratische Funktionen | Höhe eines Balls h(t) = −5t² + 10t + 1,5 mit Scheitel S(1 \| 6,5). |  |
| **Anzahl der Nullstellen** | Quadratische Gleichungen | Drei Parabeln mit zwei, einer und keiner Nullstelle – Zusammenhang mit der Diskriminante. |  |
| **Parabel und Gerade** | Quadratische Gleichungen | Schnittpunkte von Parabel und Gerade – x² − 2 = x graphisch lösen. |  |
| **Umkehrfunktion** | Quadratwurzeln | Quadratwurzel als Umkehrfunktion: f(x) = x² für x ≥ 0 an y = x gespiegelt ergibt y = √x. |  |
| **Potenzfunktionen x^n** | Potenzfunktionen | Schar f_n(x) = xⁿ für n = 1; 2; 3; 4 – Symmetrie und Verlauf vergleichen. |  |
| **Negative Exponenten** | Potenzfunktionen | f(x) = x⁻¹ und g(x) = x⁻² mit Asymptoten. |  |
| **Gerade und ungerade Exponenten** | Potenzfunktionen | x², x⁴ (achsensymmetrisch) und x³, x⁵ (punktsymmetrisch) – alle durch (1 \| 1). |  |

### Jahrgangsstufe 10 (15 Vorlagen)

| Vorlage | Lernbereich | Inhalt | Lösung |
|---|---|---|---|
| **Exponentialfunktionen b^x** | Exponentielles Wachstum und Logarithmus | Schar f_b(x) = bˣ für b = 0,5; 2; 3 – alle durch (0 \| 1). |  |
| **Exponentialfunktion a · b^x** | Exponentielles Wachstum und Logarithmus | Anfangswert a und Wachstumsfaktor b mit Schiebereglern. |  |
| **Wachstum (Sachaufgabe)** | Exponentielles Wachstum und Logarithmus | Exponentielles Wachstum mit Einheiten an den Achsen und Definitionsbereich. |  |
| **Zinseszins** | Exponentielles Wachstum und Logarithmus | Kapital K(t) = 1000 · 1,03^t: Verdopplungszeit ablesen. |  |
| **Halbwertszeit** | Exponentielles Wachstum und Logarithmus | Radioaktiver Zerfall N(t) = 100 · 0,5^(t/5) – Halbwertszeit ablesen. |  |
| **Exponentialgleichung graphisch lösen** | Exponentielles Wachstum und Logarithmus | 2ˣ = 5 ablesen: x = log₂(5) ≈ 2,32. |  |
| **Logarithmus als Umkehrfunktion** | Exponentielles Wachstum und Logarithmus | f(x) = 2ˣ an y = x gespiegelt ergibt y = log₂(x). |  |
| **Sinus im Gradmaß** | Sinus- und Kosinusfunktion | sin(x) von 0° bis 360°, x-Achse in 90°-Schritten. |  |
| **Trigonometrie im Bogenmaß** | Sinus- und Kosinusfunktion | sin und cos mit Achsenbeschriftung in Vielfachen von π. |  |
| **Allgemeine Sinusfunktion** | Sinus- und Kosinusfunktion | f(x) = a·sin(b·(x − c)) + d: Amplitude, Periode und Verschiebung mit Schiebereglern. |  |
| **Periode bestimmen** | Sinus- und Kosinusfunktion | f(x) = 2·sin(πx/2): Amplitude 2, Periode 4 – Term als Lösung verborgen. | ✓ |
| **Nullstellen aus Linearfaktoren** | Ganzrationale Funktionen | f(x) = 0,5(x + 2)(x − 1)(x − 3) – Nullstellen und Vorzeichenwechsel. |  |
| **Symmetrie** | Ganzrationale Funktionen | Achsensymmetrisch (gerade Exponenten) und punktsymmetrisch (ungerade Exponenten). |  |
| **Verhalten im Unendlichen** | Ganzrationale Funktionen | Vier ganzrationale Funktionen – der Term höchster Potenz entscheidet. Zuordnen A–D. |  |
| **Graphen zuordnen** | Ganzrationale Funktionen | Vier Graphen verschiedener Funktionstypen mit A–D, ohne Funktionsterme. |  |

### Jahrgangsstufe 11 (12 Vorlagen)

| Vorlage | Lernbereich | Inhalt | Lösung |
|---|---|---|---|
| **Graph verschieben und strecken** | Spezielle Eigenschaften von Funktionen | g(x) = a·f(x − b) + c: Einfluss der Parameter auf den Graphen von f. |  |
| **Funktionsschar** | Spezielle Eigenschaften von Funktionen | f_a(x) = a·x² − 2 für mehrere a, jede Kurve beschriftet. |  |
| **Abschnittsweise definiert** | Spezielle Eigenschaften von Funktionen | Funktion mit Sprungstelle – Randpunkte gefüllt bzw. offen. |  |
| **Polstelle und waagrechte Asymptote** | Gebrochen-rationale Funktionen | f(x) = (2x + 1)/(x − 1): Polstelle x = 1, Grenzverhalten y → 2. |  |
| **Gebrochen-rationale Funktion** | Gebrochen-rationale Funktionen | f(x) = (x² + 1)/(x − 1) mit Polstelle und schiefer Asymptote. |  |
| **Sekante und Tangente** | Differentialrechnung | Sekante durch P und Q, Tangente in P – vom Differenzen- zum Differentialquotienten. |  |
| **Ableitungsgraph skizzieren** | Differentialrechnung | Graph von f gegeben; f′ ist als Lösung verborgen – skizzieren, dann „Lösung zeigen“. | ✓ |
| **Graph von f aus f′ skizzieren** | Differentialrechnung | Der Graph von f′ ist gegeben; eine passende Funktion f ist als Lösung verborgen. | ✓ |
| **Graph und Ableitungsgraph zuordnen** | Differentialrechnung | Drei Graphen A–C und drei Ableitungsgraphen 1–3 – welche gehören zusammen? |  |
| **Monotonie und Ableitung** | Differentialrechnung | f und f′ gemeinsam: Wo f′ > 0 ist, steigt f; Nullstellen von f′ sind Extremstellen. |  |
| **Krümmung und Wendepunkt** | Differentialrechnung | f, f′ und f″: Am Wendepunkt hat f′ ein Extremum und f″ eine Nullstelle. |  |
| **Kurvendiskussion** | Differentialrechnung | Polynom 3. Grades mit Nullstellen, Extrema und Wendepunkt (exakt). |  |

### Jahrgangsstufe 12 (11 Vorlagen)

| Vorlage | Lernbereich | Inhalt | Lösung |
|---|---|---|---|
| **e-Funktion und ln** | Untersuchung von Funktionen | f(x) = eˣ und die Umkehrfunktion ln(x), gespiegelt an y = x. |  |
| **Zusammengesetzte Funktion** | Untersuchung von Funktionen | f(x) = x·e^(−x): Hochpunkt, Wendepunkt und waagrechte Asymptote. |  |
| **Funktion mit ln** | Untersuchung von Funktionen | f(x) = ln(x)/x: Hochpunkt bei x = e, Asymptote y = 0. |  |
| **Abkühlung (Sachaufgabe)** | Untersuchung von Funktionen | T(t) = 20 + 60·e^(−0,1t): Kaffee kühlt auf Raumtemperatur ab. |  |
| **Ableitung von Sinus** | Untersuchung von Funktionen | f(x) = sin(x) und f′(x) = cos(x) im Bogenmaß. |  |
| **Stammfunktionen** | Untersuchung von Funktionen | Schar von Stammfunktionen F mit C = −1, 0, 1. |  |
| **Binomialverteilung: P(X ≤ k)** | Zufallsgrößen und Binomialverteilung | Histogramm von B(20; 0,3) mit markiertem Bereich P(X ≤ 4). |  |
| **Erwartungswert und Standardabweichung** | Zufallsgrößen und Binomialverteilung | B(50; 0,4) mit μ = 20 und μ ± σ – Werte in der σ-Umgebung markiert. |  |
| **Einfluss von p** | Zufallsgrößen und Binomialverteilung | B(20; 0,2) und B(20; 0,7): Je größer p, desto weiter rechts liegt das Maximum. |  |
| **Hypothesentest: Ablehnungsbereich** | Einseitiger Signifikanztest | Rechtsseitiger Test mit B(50; 0,5): Ablehnungsbereich {32; …; 50}, Signifikanzniveau 5 %. |  |
| **Linksseitiger Test** | Einseitiger Signifikanztest | H₀: p ≥ 0,6 mit n = 50: Ablehnungsbereich {0; …; 23}, Signifikanzniveau 5 %. |  |

### Jahrgangsstufe 13 (10 Vorlagen)

| Vorlage | Lernbereich | Inhalt | Lösung |
|---|---|---|---|
| **Ober- und Untersumme** | Flächeninhalt und bestimmtes Integral | Fläche mit Rechtecken annähern – Anzahl einstellbar. |  |
| **Fläche unter dem Graphen** | Flächeninhalt und bestimmtes Integral | Integral von 0 bis 2 als schraffierte Fläche. |  |
| **Orientierter Flächeninhalt** | Flächeninhalt und bestimmtes Integral | Integral von −1 bis 2 über f(x) = x² − 1: Flächen unterhalb der x-Achse zählen negativ. |  |
| **Integralfunktion** | Flächeninhalt und bestimmtes Integral | f(x) = x − 1 und die Integralfunktion I(x) = ∫₀ˣ f(t) dt = ½x² − x. |  |
| **Änderungsrate und Bestand** | Flächeninhalt und bestimmtes Integral | Zuflussrate r(t) = −0,5t² + 2t; die Fläche von 0 bis 4 ist die zugeflossene Wassermenge. |  |
| **Normalverteilung: σ-Regeln** | Normalverteilung | N(100; 15) mit μ ± σ: Etwa 68,3 % der Werte liegen zwischen 85 und 115. |  |
| **Normalverteilung: P(X ≤ a)** | Normalverteilung | Körpergröße N(170; 8): P(X ≤ 180) als Fläche unter der Glockenkurve. |  |
| **Normalverteilung als Näherung** | Normalverteilung | B(100; 0,5) mit darübergelegter Glockenkurve (μ = 50, σ = 5). |  |
| **Einfluss von σ** | Normalverteilung | Drei Normalverteilungen mit μ = 0 und σ = 0,5; 1; 2. |  |
| **Gaußsche Glockenkurve untersuchen** | Normalverteilung | φ(x) = e^(−x²/2)/√(2π): Hochpunkt, Wendepunkte bei x = ±1, Asymptote y = 0. |  |

### Allgemein (5 Vorlagen)

| Vorlage | Lernbereich | Inhalt | Lösung |
|---|---|---|---|
| **Leeres Koordinatensystem** | Arbeitsblatt | Karopapier von −6 bis 6 – zum Selbstzeichnen oder Skizzieren mit dem Stift. |  |
| **Punkte ablesen** | Arbeitsblatt | Fünf Punkte auf Karopapier ohne Koordinaten – Koordinaten ablesen und notieren. |  |
| **Wertetabelle ausfüllen** | Arbeitsblatt | f(x) = x² − 2x mit lückenhafter Wertetabelle (Reiter Daten) – danach den Graphen zeichnen. | ✓ |
| **Graph skizzieren und prüfen** | Skizzieren & prüfen | Aufgabe als Text, der Graph ist als Lösung verborgen: skizzieren, dann L drücken. | ✓ |
| **Messwerte & Ausgleichsgerade** | Physik & Messwerte | Messreihe mit linearer Regression – Werte im Daten-Tab ändern. |  |

*Insgesamt 77 Vorlagen.*
<!-- ANHANG-A-END -->

---

## Anhang B: Checkliste vor der Stunde

**Eine Woche vorher**

- [ ] Vorlagen oder Graphen ausgewählt, Projekt als `.plotoria`-Datei gesichert
- [ ] Schulaufgabe: Druckbogen als PDF erzeugt (Skalierung 100 %), Maßstab mit dem Lineal geprüft
- [ ] Lösungsblatt mit **Lösungen einblenden** erzeugt, Kurvendiskussion gegengeprüft

**Am Tag davor**

- [ ] Plotoria einmal mit Internet geöffnet (Offline-Modus), im Flugmodus getestet
- [ ] Projektdatei auf dem Schulrechner oder USB-Stick verfügbar
- [ ] Farbthema **Projektor**, Schriftgröße am Beamer geprüft
- [ ] Tabs in der Reihenfolge der Stunde

**Zu Stundenbeginn**

- [ ] Startabfrage am Schulrechner: „Ablehnen“ oder „Speichern erlauben“ bewusst gewählt
- [ ] Für Skizzieren: Stift, Maus oder Whiteboard-Eingabe getestet, Taste `L` funktioniert
- [ ] Rückfallebene: Graph als PNG auf Folie oder im Foliensatz

---

## Anhang C: Kurzreferenz Eingabe und Tastenkürzel

### Tastenkürzel

| Kürzel | Funktion |
|---|---|
| `Strg + Z` / `Strg + Y` | Rückgängig / Wiederholen |
| `Strg + S` / `Strg + O` | Projekt sichern / öffnen |
| `Strg + E` / `Strg + P` | Exportieren / Druckbogen |
| `V` `P` `T` `A` `B` `N` `S` | Werkzeuge (S = Skizze) |
| `L` | Lösung zeigen / verbergen |
| `Pos1`, `+` / `−` | Ansicht zurücksetzen, Zoomen |
| `Entf` | Ausgewähltes Objekt löschen |
| `?` | Hilfe |
| `Esc` | Werkzeug oder Dialog beenden |

### Eingabe auf einen Blick

| Aufgabe | Eingabe |
|---|---|
| Term | `x^2 - 4` |
| Funktion mit Namen | `f(x) = sin(x)` |
| Definitionsbereich | `f(x) = x^2 für 0 ≤ x < 3` |
| abschnittsweise | `f(x) = x^2 für x < 1; 2x - 1 für x ≥ 1` |
| Schar | `f_a(x) = a*x^2 für a = 1, 2, 3` |
| Ableitung | `f'`, `f''` |
| Punkt | `A(2|3)` |
| senkrechte Gerade | `x = 2` |
| Verteilung | `X ~ B(20; 0,3); P(X ≤ 4)` |
| Normalverteilung | `X ~ N(100; 15)` |

### Exportgrößen

| Zweck | Einstellung |
|---|---|
| Schulheft, Karopapier | Karopapier, Maßstab 2 Kästchen = 1 cm, PNG 300 dpi |
| Arbeitsblatt in Word | „1 Einheit = 1 cm“, PNG 300 dpi |
| LaTeX-Dokument | TikZ, `\usepackage{pgfplots}` |
| Folie oder Beamer | SVG oder PNG, Farbthema Projektor |
| Verteilungen | Breite × Höhe in cm |

---

## Anhang D: Stundenentwürfe

Alle Entwürfe sind Vorschläge, nicht erprobt. Zeiten für eine Unterrichtsstunde von 45 Minuten.

### D.1 Jahrgangsstufe 8: Gerade y = mx + t

*Ziel: m und t aus dem Graphen bestimmen und mit Reglern prüfen. Vorbereitung: Vorlagen „Gerade y = mx + t“ und „Geraden zuordnen“, Karopapier.*

| Zeit | Phase | Was passiert |
|---|---|---|
| 5 min | Einstieg | Zwei Geraden auf Karopapier am Beamer. Frage: Wodurch unterscheiden sie sich? |
| 12 min | Erarbeitung | Regler für m und t live bewegen. Vorhersage per Handzeichen, dann zeigen. Steigungsdreieck einblenden. |
| 15 min | Übung | Arbeitsblatt „Geraden zuordnen“ (A, B, C), Einzel- oder Partnerarbeit. Terme bestimmen. |
| 8 min | Sicherung | Ergebnisse am Beamer mit Plotoria prüfen. Hefteintrag: Steigung und y-Achsenabschnitt. |
| 5 min | Abschluss | Exit-Ticket: Welche Gerade hat m = −1 und t = 2? Skizze im Heft. |

### D.2 Jahrgangsstufe 9: Wurfparabel

*Ziel: Scheitelform und Nullstellen an einer Sachaufgabe nutzen. Vorbereitung: Vorlage „Wurfparabel (Sachaufgabe)“.*

| Zeit | Phase | Was passiert |
|---|---|---|
| 5 min | Einstieg | Ein Ball fliegt. Welche Funktion beschreibt die Bahn? Skizze im Heft. |
| 15 min | Erarbeitung | Vorlage zeigen. Scheitelpunkt, Nullstellen, Wurfweite ablesen und rechnen. |
| 15 min | Übung | Arbeitsblatt mit zwei Würfen. Terme bestimmen, Graphen vergleichen. |
| 10 min | Sicherung | Kontrolle am Beamer, Modellgrenzen besprechen (ohne Luftwiderstand). |

### D.3 Jahrgangsstufe 11: Ableitungsgraph skizzieren

*Ziel: Aus dem Graphen von f den Graphen von f′ skizzieren. Vorbereitung: Vorlage „Ableitungsgraph skizzieren“, Whiteboard oder Tablet.*

| Zeit | Phase | Was passiert |
|---|---|---|
| 5 min | Einstieg | Graph von f, Tangente mit Steigungsdreieck an zwei Stellen. |
| 12 min | Erarbeitung | Lehrkraft erklärt: Extrema von f sind Nullstellen von f′, Monotonie gibt das Vorzeichen. |
| 15 min | Übung | Zwei Lernende skizzieren am Whiteboard (Stift), die Klasse kommentiert. `L` löst auf. |
| 8 min | Sicherung | Toleranzschlauch besprechen: Wo liegt die Skizze falsch und warum? Hefteintrag. |
| 5 min | Abschluss | Exit-Ticket: Skizziere f′ zu einem neuen Graphen aus dem Heft. |

### D.4 Jahrgangsstufe 12: Ablehnungsbereich beim Hypothesentest

*Ziel: Den Ablehnungsbereich am Histogramm lesen. Vorbereitung: Vorlage „Hypothesentest: Ablehnungsbereich“, `X ~ B(50; 0,5)`.*

| Zeit | Phase | Was passiert |
|---|---|---|
| 5 min | Einstieg | Eine Münze wird 50-mal geworfen, 32-mal Kopf. Ist die Münze fair? |
| 15 min | Erarbeitung | Histogramm zeigen, Bereich „von 32“ markieren, P(X ≥ 32) ablesen. Signifikanzniveau besprechen. |
| 15 min | Übung | Eigene Hypothesentests aus dem Arbeitsblatt, mit Plotoria prüfen. |
| 10 min | Sicherung | Fehler 1. Art, Ablehnungsbereich im Heft festhalten. |

### D.5 Jahrgangsstufe 13: Ober- und Untersumme

*Ziel: Das bestimmte Integral als Grenzwert von Ober- und Untersummen erleben. Vorbereitung: Vorlage „Ober- und Untersumme“.*

| Zeit | Phase | Was passiert |
|---|---|---|
| 5 min | Einstieg | Fläche unter einer Parabel schätzen. Wie genau geht das? |
| 15 min | Erarbeitung | Rechtecke von 4 auf 8, 16, 32 erhöhen. U und O laufen auf den Integralwert zu. |
| 15 min | Übung | Arbeitsblatt: Untersumme und Obersumme berechnen, Integral bestimmen. |
| 10 min | Sicherung | Orientierter Flächeninhalt am Beispiel unter der x-Achse. |

---

## Anhang E: Hinweise für Fachschaft und Schul-IT

**Technik**

- Plotoria ist eine statische Webseite ohne Build-Schritt. Alle Bibliotheken liegen im Ordner `vendor/` (d3, KaTeX, nerdamer mit big.js und BigInteger.js). Es wird nichts nachgeladen.
- Läuft im Browser (getestet wurde Chromium; Safari, Firefox und iPad sind nicht abgenommen, siehe Kapitel 17). Der Offline-Modus (Service Worker) funktioniert nur über http oder https.
- Für den lokalen Betrieb reicht ein Webserver im Projektordner, zum Beispiel `python3 -m http.server 8080`. Tests (Node.js ab Version 18) mit `npm test`.

**Datenschutz**

- Keine Cookies, kein Tracking, keine Anmeldung. Speichern nur mit Zustimmung beim Start.
- Auslieferung über GitHub Pages: Es gelten die Datenschutzbestimmungen von GitHub. Wer das nicht möchte, kann Plotoria auf einem eigenen Webserver bereitstellen.

**Lizenz**

- Plotoria steht unter CC BY-NC 4.0 (Namensnennung, nicht-kommerziell). Urheber: Tobias Schmidbauer. Weitergabe und Weiterentwicklung für nicht-kommerzielle Zwecke sind erlaubt, mit Namensnennung und Hinweis auf Änderungen.
- Die Bibliotheken in `vendor/` stehen unter ihren eigenen Lizenzen (ISC, MIT, Unlicense), siehe `vendor/README.md`.

**Vorschlag für die Fachschaft**

- Eine gemeinsame `.plotoria`-Sammlung und eine Datei mit eigenen Vorlagen auf dem Fachschaftslaufwerk führen, nach Jahrgangsstufe geordnet.
- Plotoria-Grafiken für Schulaufgaben immer im Maßstab „1 Einheit = 1 cm“ oder Karopapier exportieren, damit alle Blätter gleich aussehen.

---

*Plotoria ist ein privates Projekt von Tobias Schmidbauer, mit Unterstützung von KI-Assistenten entwickelt (Google Antigravity, Claude). Diese Handreichung wurde KI-gestützt erstellt. Die Seite ist ein privates Angebot und steht in keinem Zusammenhang mit einem Dienstherrn oder einer Schule.*
