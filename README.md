# FastAPI App

Diese Anwendung ist ein kleines API-Projekt mit FastAPI.

## Voraussetzungen

- Python 3.10+
- `pip`

## Installation

1. Abhaengigkeiten installieren:

```bash
pip install -r requirements.txt
```

## Anwendung starten

Zum Starten der App im Entwicklungsmodus:

```bash
uvicorn main:app --reload
```

Danach ist die API standardmaessig erreichbar unter:

- http://127.0.0.1:8000

## API-Dokumentation

FastAPI stellt automatisch interaktive Dokumentation bereit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Projektstruktur

```text
.
|- main.py
|- requirements.txt
|- README.md
```