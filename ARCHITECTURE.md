# immobrowse
Stand: 2026-07-29, geprüft gegen Commit f23eac8

## Zweck
Immobilien-Such-API. Stellt Immobiliendaten aus `openimmodb` für die öffentliche
Suche/Anzeige bereit (Frontend-Consumer wie Immobilien-Portale/Widgets).

## Stack & Einstiegspunkte
Python 3, Flask/`wsgilib`, Peewee via `peeweeplus`. Backend-Layout unter
`backend/`; Package `immobrowse`. ⚠️ ANNAHME: zusätzlich JS-/Frontend-Anteil zur
Einbindung in Webseiten.

## Schnittstellen
### Konsumiert
- **Dependencies:** `openimmo`, `openimmodb` (Datenquelle), `mdb`, `configlib`,
  `flask`, `wsgilib`, `peewee`, `peeweeplus`.

### Bietet an
- **Such-/Browse-API** (WSGI) über Immobilien aus `openimmodb`; von Portalen/
  Widgets konsumiert.

## Deployment / Laufzeit
WSGI-Anwendung. ⚠️ ANNAHME: öffentlich erreichbare Such-API; Auslieferung per
mod_wsgi/uwsgi. Nachfolger/Ergänzung zur älteren `immosearch`-API.

## Ersetzbarkeit
Kopplungsgrad: **mittel**. Lesende API über `openimmodb`; an dessen Schema
gebunden. Ein Ersatz müsste dieselben Such-/Response-Formate liefern.

## Weitere Doku
- `README.md` (Zweck: Real-Estates-Search-API).
- Verwandt: `openimmodb`, `immosearch`, `immobit`.
- ⚠️ ANNAHME: Zentrales Repo `homeinfo-architektur` (Ordner `komponenten/`) noch
  nicht geprüft.
