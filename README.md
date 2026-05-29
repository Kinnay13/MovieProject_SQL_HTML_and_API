# My Movie Database 🎬

Eine CLI-Anwendung zur Verwaltung einer Filmsammlung mit automatischer Datenbeschaffung über die OMDb API und Website-Generierung.

## Features

- 🎥 Filme hinzufügen (automatisch via OMDb API)
- 📋 Filme auflisten und durchsuchen
- ⭐ Bewertungen verwalten
- 📊 Statistiken anzeigen (Durchschnitt, Median, beste/schlechteste Filme)
- 🎲 Zufälligen Film vorschlagen
- 🌐 Statische HTML-Website generieren

## Quick Start

### Installation

```bash
# Virtual Environment erstellen
python -m venv .venv

# Windows: Virtual Environment aktivieren
.venv\Scripts\activate

# macOS/Linux: Virtual Environment aktivieren
source .venv/bin/activate

# Abhängigkeiten installieren
pip install -r requirements.txt
```

### Anwendung starten

Vor dem Hinzufügen neuer Filme muss der OMDb API-Key als Umgebungsvariable gesetzt sein:

```powershell
$env:OMDB_API_KEY="dein_api_key"
```

```bash
python main.py
```

## Verwendung

Nach dem Start der Anwendung erscheint ein Menü mit folgenden Optionen:

```text
0. Exit                     - Anwendung beenden
1. List movies              - Alle Filme anzeigen
2. Add movie                - Neuen Film hinzufügen (via OMDb API)
3. Delete movie             - Film löschen
4. Update movie             - Filmbewertung aktualisieren
5. Stats                    - Statistiken anzeigen
6. Random movie             - Zufälligen Film vorschlagen
7. Search movie             - Film suchen
8. Movies sorted by rating  - Filme nach Bewertung sortiert anzeigen
9. Generate website         - HTML-Website generieren
```

## Beispiele

### Film hinzufügen

```text
Enter choice (0-9): 2
Enter movie title: Inception
```

Die Filmdaten werden automatisch über die OMDb API abgerufen und in der Datenbank gespeichert.

### Website generieren

```text
Enter choice (0-9): 9
```

Die Website wird unter folgendem Pfad erstellt:

```text
static/generated/index.html
```

Die Datei kann anschließend im Browser geöffnet werden.

## Projektstruktur

```text
Movies_Enhanced/
├── data/
│   └── movies.db
├── static/
│   ├── css/
│   ├── templates/
│   └── generated/
├── storage/
│   ├── __init__.py
│   └── movie_storage_sql.py
├── tests/
│   └── sanity_check.py
├── main.py
├── movies.py
├── movie_storage_sql.py
├── requirements.txt
└── README.md
```

## Technologien

- Python 3.14
- SQLAlchemy 2.0.23
- SQLite
- OMDb API
- HTML/CSS

## Hinweise

- Zum Hinzufügen neuer Filme ist eine Internetverbindung erforderlich.
- Die kostenlose OMDb API hat ein tägliches Anfrage-Limit.
- Die generierte Website befindet sich unter `static/generated/index.html`.
- Der OMDb API Key wird über die Umgebungsvariable `OMDB_API_KEY` gelesen und sollte nicht öffentlich auf GitHub hochgeladen werden.

## Entwicklung

### Tests ausführen

```bash
python tests/sanity_check.py
```

### Code-Style prüfen

```bash
pylint main.py storage/
```

## Lizenz

Bildungsprojekt

## Autor

Yannik
