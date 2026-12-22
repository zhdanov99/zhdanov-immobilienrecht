# Website Zhdanov Kanzlei

Statische Website auf GitHub Pages (Branch `main`), Adresse: zhdanov-kanzlei.de.

## Texte und Seiten ändern

Die 28 Seiten (7 Seiten in 4 Sprachen) werden erzeugt, bitte nicht die HTML-Dateien selbst ändern:

1. Texte in `_src/texte.py`, Aufbau der Seiten in `_src/bau.py`, Gestaltung in `css/site.css`, Verhalten in `js/site.js`.
2. `python _src/bau.py` ausführen (nur Python, keine weiteren Pakete).
3. Lokal ansehen: `python -m http.server 8000`, dann `http://localhost:8000`.

Von Hand gepflegt werden `impressum.html` und `datenschutz.html` (mit `css/styles.css`, Sprachauswahl über Transable).

## Kontaktformular

Versand über FormSubmit an office@zhdanov-kanzlei.de. Die Adresse muss dort einmalig über den Link in der
ersten E-Mail von FormSubmit bestätigt werden.

## Bilder

Quellen und Lizenzen stehen im Impressum unter "Bildnachweis".

## Frühere Fassungen

Tags `live-2026-12-14` und `live-2026-12-22-abend`.

## Bewertungen und Artikel

`_src/quellen.py` enthält die Bewertungen und Artikel von anwalt.de sowie Note und Anzahl bei Google und anwalt.de.
Kommt etwas dazu: dort eintragen, `STAND` und die Zahlen anpassen, dann `python _src/bau.py`.
Nur Bewertungen mit 5 Sternen, immer im Wortlaut. Der Hinweis unter den Karten (Auswahl, Links zu allen Bewertungen, keine Prüfung) muss bleiben. Rezensionen von Google nur mit Einwilligung der Verfasser zitieren, das verlangt Google;
ohne Einwilligung sind Note, Anzahl mit Datum und Link erlaubt.
