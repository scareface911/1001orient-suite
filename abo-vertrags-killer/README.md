# ZACK! WEG DAMIT! – Der Abo- & Vertrags-Killer

Aktuelle Version für eine jüngere, digitale Zielgruppe: ruhiges Atelier-Cover in Papierweiß und Anthrazit mit einem Vermillion-Akzent, präziser geometrischer Illustration, strikt schwarz-weißem Innenleben und einer direkten, humorvollen Textsprache.

## Druckdateien

- `ZACK_WEG_DAMIT_COVER.pdf`: zwei Cover-Seiten, Vorder- und Rückseite, jeweils 5 × 8 inch
- `ZACK_WEG_DAMIT_COVER.png`: PNG-Vorschau des Vordercovers
- `ZACK_WEG_DAMIT.pdf`: 120 Seiten schwarz-weißes Innenleben im Format 5 × 8 inch

## Editierbare Dateien

- `manuscript.md`: vollständiges Manuskript
- `generate_book.py`: Generator für Manuskript und Innenleben, startet zusätzlich den Cover-Generator
- `generate_cover.py`: Cover-Generator mit ReportLab und echter Display-Typografie
- `assets/`: IBM Plex Sans inklusive OFL-Lizenz
- `requirements.txt`: Python-Abhängigkeiten für Cover-PDF und PNG-Vorschau
- `.gitattributes`: behandelt PDFs und PNGs als Binärdateien

## Neu erzeugen

```bash
python3 -m pip install -r requirements.txt
python3 generate_book.py
```

Das Cover kann auch separat neu erzeugt werden:

```bash
python3 generate_cover.py
```

## Hinweis für die Druckerei

Das Cover-PDF enthält Vorder- und Rückseite ohne Specific, Buchrücken und Beschnitt. Specific, Rückenbreite, Beschnitt und Farbmodus vor dem Druck mit der Druckerei abstimmen. Das Innenleben hat bereits das Format 5 × 8 inch und 120 Seiten.
