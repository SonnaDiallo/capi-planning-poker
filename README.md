# CAPI Planning Poker

> **Groupe B3-3** — Architecture modulaire en Python : `src/core/`, `src/persistence/` et `src/ui/` (`console.py`, `tk_app.py`).

| Action | Commande | État |
| :--- | :--- | :--- |
| App / Console / GUI | `python -m src.main` · `python -m src.ui.console` · `python -m src.ui.tk_app` | Prêt |
| Tests unitaires | `python -m pytest tests` | **7/7 OK** (CI verte · PR #3) |

* **Docs & IA** : `R0`, `R1` et `R2` figés en l'état · journal dans `AI_LOG.md` (ChatGPT, Claude ; Copilot non utilisé).
* **Choix** : séparation stricte des couches ; preuves complémentaires consolidées dans le rapport final.
* **Limites** : cas `reprendre` (café isolé) et liste vide `[]` sans test auto ; vérifs manuelles (`save_io.py`, `backlog_io.py`, `export_io.py`) et rendu `tk_app.py` à caler avec Sonna.
