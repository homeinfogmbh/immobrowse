# Changelog

- 2026-12-04 — Tobias Erlacher: Debug-Modus aus (immobrowse und barrierfree): unerwartete Fehler liefern nur noch `Internal server error.` (500) statt des Tracebacks; Traceback landet im uwsgi-Log
- 2026-11-23 — Tobias Erlacher: alle Routen in `peeweeplus.connected()` (eine DB-Verbindung pro Request statt pro Query); Listen (`/list/<customer>`, barrierfree `/list`) laden die Exposé-Daten gebündelt über `Immobilie.prefetch_full()` (Fallback ohne); `filedb` als Dependency
- 2026-07-29 — Tobias Erlacher: CHANGELOG eingeführt (Claude-Onboarding)
