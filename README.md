# CAPI Planning Poker

Application Planning Poker en Python (groupe B3-3) avec séparation `src/core/`, `src/persistence/` et `src/ui/` (`console.py`, `tk_app.py`).
Lancement : `python -m src.main`, `python -m src.ui.console` ou `python -m src.ui.tk_app` ; tests : `python -m pytest tests` (7/7 OK, CI verte sur PR #3).
Les documents de référence (`R0`, `R1`, `R2`) sont conservés en l'état ; le journal IA est dans `AI_LOG.md` (ChatGPT, Claude ; Copilot non utilisé).
Choix : garder les couches isolées et regrouper les preuves complémentaires dans le rapport final.
Limites : cas `reprendre` (café isolé) et liste vide `[]` non couverts par un test auto.
Vérifications manuelles de persistance (`save_io.py`, `backlog_io.py`, `export_io.py`) et rendu visuel de `tk_app.py` à consolider avec Sonna.
