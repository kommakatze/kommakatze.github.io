# Komma ermittelt – Sprachdetektei

Lernspiele, Puzzles und Quizze von Sebastian Wolf, veröffentlicht über GitHub Pages (Repository kommakatze.github.io in der Organisation kommakatze) unter https://www.kommakatze.de/.
Die Lernmaterialien stehen unter CC BY-SA 4.0 (Einzelheiten und Schriftlizenzen: `lizenzen.html`).

## Ordner

```
index.html            Startseite (Fallakten, Aktenzeichen, Menü für Lehrkräfte)
impressum.html        Impressum
404.html              Seite für falsche Adressen (GitHub Pages zeigt sie automatisch)
datenschutz.html      Hinweis zum Datenschutz
lizenzen.html         Lizenz der Materialien und der Schriften
assets/css/           Gestaltung für Startseite und Rechtsseiten
assets/js/            tageszeit.js (Tag/Nacht nach Uhrzeit), startseite.js, einwilligung.js (Quelle des Einwilligungs-Blocks)
assets/fonts/         Pixelify Sans mit Lizenz (OFL.txt)
assets/bilder/        Symbol für den Browser-Tab
Programme/            Lernspiele, Puzzle-Generator, Quiz-Generator, Quiz-Player
Programme/puzzles/    fertige Puzzles und Quizze und die Code-Liste liste.js
werkzeuge/            einwilligung_einbauen.py (baut einwilligung.js in die Spiele ein),
                      pruefen.py (prüft die Regeln dieser Website, siehe unten)
.github/workflows/    pruefen.yml (GitHub führt pruefen.py bei jedem Push aus)
robots.txt            Hinweis für Suchmaschinen, verweist auf sitemap.xml
sitemap.xml           Liste der Seiten für Suchmaschinen (neue Lernspiele hier ergänzen)
LICENSE               Lizenztext CC BY-SA 4.0
```

## Automatische Prüfung

`python3 werkzeuge/pruefen.py` prüft, ob die Regeln dieser Website eingehalten sind. GitHub führt die Prüfung
bei jedem Push aus; schlägt sie fehl, erscheint neben dem Commit ein rotes Kreuz (Einzelheiten im Reiter „Actions“).
Geprüft wird:

- Im Hauptordner liegen nur die bekannten Ordner und Dateien (keine versehentlich hochgeladene Kopie).
- Der Einwilligungs-Block steckt wortgleich in jedem Spiel, das etwas speichert.
- `Programme/puzzles/liste.js` und die Dateien im Ordner passen zusammen.
- Jede Seite hat Content-Security-Policy, `no-referrer`, `lang="de"` und einen Titel; Programme haben ein Favicon
  und den Titel „… – Komma ermittelt“; das Zoomen bleibt erlaubt.
- Keine Seite lädt etwas von fremden Servern; die Skripte sind fehlerfrei lesbar.

## Neues Puzzle oder Quiz hinzufügen

1. Die exportierte Datei in `Programme/puzzles/` ablegen.
2. In `Programme/puzzles/liste.js` eine Zeile ergänzen: `CODE   Dateiname.html   # Notiz`
   (Der Generator zeigt die fertige Zeile unter „Zeile für die Code-Liste“ an.)
3. Kontrolle: Auf der Startseite „Für Lehrkräfte“ → „Code-Liste prüfen“.

Die Startseite liest dieselbe Liste: Ein Aktenzeichen öffnet die passende Datei direkt in der Spiel-Ebene
(abgeschottet wie im Quiz-Player). Der Quiz-Player selbst bleibt für ältere Links (`Programme/Der-Quiz-Player.html#CODE`)
und für „Code-Liste prüfen“.

## Spiel-Ebene

- Zurück und Vollbild gibt es nur in der Leiste der Spiel-Ebene. Das Spiel-Fenster darf kein eigenes Vollbild anfordern
  (`allow="fullscreen 'none'"`); die Spiele blenden ihren Vollbild-Knopf dann aus. Einzeln geöffnet behalten sie ihn.
- Impressum, Datenschutz und Lizenzen öffnen sich aus der Spiel-Ebene in einem neuen Tab, damit der Spielstand erhalten bleibt.
- Die Spiele zeigen in der Detektei keine eigenen Rechtslinks; die Leiste übernimmt das. Einzeln geöffnet zeigen alle Lernspiele,
  der Quiz-Player und die Generatoren kleine Links auf dieselben Seiten (Impressum, Datenschutz, Lizenzen).
  Erkennung: Ein kurzes Skript im Kopf jeder Datei setzt die Klasse `eingebettet`, wenn die Datei in einem iframe läuft.

## Geheimfach

- Der Pinselbecher auf Idas Schreibtisch öffnet „Kommas Bilderbuch-Werkstatt“ (Easter-Egg, `#geheim/bilderbuch`); Komma sagt vorher „Miau! Lass uns etwas gestalten!“.

## Das Sagenarchiv (Fall 4, Nachfolger des Zeitfadens)

Tempus-Training mit 16 Sagen: Griechenland und Rom (Ikarus, Midas, Polyphem, Arachne, Orpheus, Romulus und Remus),
Ritter und Helden (Siegfried, Lohengrin, Laurin, Wieland, Parzival) und Bayern (Teufelstritt, Steinerne Brücke,
Watzmann, Untersberg, Drache von Furth).

- **Stufen** im Lehrkräfte-Menü: 1 = Präsens (drei Verwendungen) und Futur I wie im Schulbuch, 2 = + Präteritum und Perfekt, 3 = alle sechs Zeitformen.
- **Erzählzeit:** automatisch (Stufe 1 Präsens, sonst Präteritum) oder fest. Vorzeitiges folgt mit (Perfekt bzw. Plusquamperfekt).
- **Aufgaben:** Zeitform bestimmen, Personalform bestimmen, Verbform einsetzen (Kärtchen oder selbst schreiben), Umformen.
- **Sagen ändern oder ergänzen:** Im Skript stehen `LEX_TEXT` (Wörterbuch: Infinitiv | Präteritum | Partizip II | haben/sein | Präsens du,er)
  und `SAGEN`. In den Sätzen steht jedes gebeugte Verb in geschweiften Klammern, z. B.
  `Ikarus {stürzen 3s E !} ins Meer{}, das bis heute seinen Namen {tragen 3s pr.a ns !}.`
  Person `1s`…`3p`; Zeitform `E` = Erzählzeit, `V` = vorzeitig, sonst `pr` `pt` `pf` `pq` `f1` `f2`;
  beim Präsens `.g` (gerade), `.a` (immer gültig), `.z` (Zukunft); `ns` = Nebensatz; `!` = darf Aufgabe werden;
  `{}` = Platz für Partizip, Infinitiv oder Vorsilbe im Hauptsatz. Alle Formen werden daraus gebildet.
- Der frühere Zeitfaden ist entfernt; sein Speicher-Präfix `zeitfaden` bleibt in `einwilligung.js`, damit „Nicht merken“ alte Stände auf den Geräten mitlöscht.

## Tag und Nacht

- Die Startseite wechselt nach der Uhrzeit des Geräts (7 bis 19 Uhr Tag, sonst Nacht).
- Ein Klick auf die Schreibtischlampe oder auf den Knopf „Nacht“ in der Kopfzeile schaltet von Hand um.
  Die Wahl gilt bis zum nächsten Neuladen; gespeichert wird nichts.

## Speichern nur mit Einwilligung

Fünf Spiele merken sich Fortschritt und Einstellungen: Abteil 7, Kasus-Teich, Sagenarchiv, Wortwurfbude, Fälscherwerkstatt.
Sie tun das nur, wenn ein Erwachsener beim ersten Start „Ja, merken“ wählt (Modell wie Silbenexpress und Kommas Zählrahmen).

- Die Einwilligung (`kommas-einwilligung-v1` im Local Storage) gilt für alle Spiele dieser Website.
- „Nein, nichts speichern“ speichert nichts, auch nicht die Antwort; beim nächsten Start fragt das Spiel erneut.
- Widerruf in jedem Spiel unter „Für Lehrkräfte“ bzw. Einstellungen → „Auf diesem Gerät merken“ → „Nicht merken“:
  löscht sofort alle Spielstände der Detektei auf dem Gerät.
- Der Code steht in `assets/js/einwilligung.js` und wird wortgleich in jedes Spiel kopiert, damit die Spiele auch einzeln
  und offline laufen. Nach einer Änderung: `python3 werkzeuge/einwilligung_einbauen.py`.

## Checkliste für neue Spiele

- [ ] `<meta http-equiv="Content-Security-Policy">` (ohne Verbindungen nach außen) und `<meta name="referrer" content="no-referrer">`
- [ ] Seitentitel nach dem Schema „Spielname – Komma ermittelt“, Favicon (Komma als data:-SVG), Beschreibung
- [ ] Skript für die Klasse `eingebettet`; Rechtslinks und „Zur Detektei“ mit voller Adresse (`https://www.kommakatze.de/…`)
- [ ] Knöpfe „So geht’s“ und „Für Lehrkräfte“; Musik startet aus, kurze Geräusche an
- [ ] Speichern nur über `KommaSpeicher` (Spiel in `werkzeuge/einwilligung_einbauen.py` eintragen), Schalter „Auf diesem Gerät merken“
      im Lehrkräfte-Bereich, Eintrag in `datenschutz.html`
- [ ] Abschnitt „Über dieses Spiel“: Name, Lizenz CC BY-SA 4.0, Stand, KI-Hinweis
- [ ] Eingebettete Schriften mit Copyright-Zeile im Kopf und Eintrag in `lizenzen.html`
- [ ] `prefers-reduced-motion` beachtet
- [ ] Fallakte auf der Startseite und Route in diesem README

## Transparenzhinweis

Programmiert mit Unterstützung von KI (Claude, Anthropic). Idee, Inhalte und fachliche Prüfung: Sebastian Wolf.

## Adressen zum Verlinken

- Ein Spiel direkt öffnen: `https://www.kommakatze.de/#fall/sagenarchiv`
  (außerdem `fall/wortarten-labor`, `fall/wortwurfbude`, `fall/kasus-teich`, `fall/abteil-7`, `fall/faelscherwerkstatt`;
  die alte Adresse `fall/zeitfaden` führt zum Sagenarchiv, siehe `UMZUG` in `assets/js/startseite.js`)
- Eine Akte direkt öffnen: `https://www.kommakatze.de/#akte/GRIMM`
- Werkzeuge: `#werkzeug/puzzle-generator`, `#werkzeug/quiz-generator`, `#werkzeug/code-liste`
