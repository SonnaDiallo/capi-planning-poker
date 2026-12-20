# CAPI Planning Poker

Application Planning Poker en Python (groupe B3-3), avec séparation entre la logique métier (`src/core/`), la persistance (`src/persistence/`) et les interfaces (`src/ui/console.py`, `src/ui/tk_app.py`).

## Lancement rapide

Depuis la racine du dépôt :

```bash
python -m src.main
python -m pytest tests
python -m src.ui.console
python -m src.ui.tk_app
