# CAPI Planning Poker

> **Groupe B3-3** — Application Planning Poker développée en Python avec une architecture modulaire organisée en trois couches : `src/core/`, `src/persistence/` et `src/ui/` (`console.py`, `tk_app.py`).

| Action | Commande | État |
| :--- | :--- | :--- |
| Application console | `python -m src.main` | Prêt |
| Interface graphique | `python -m src.ui.tk_app` | Prêt |
| Tests automatisés | `python -m pytest -v` | **16/16 réussis** |

### Documentation et IA

- Documents de référence : `R0`, `R1` et `R2`.
- Critères R1 complétés, notamment pour l'exportation et la sauvegarde.
- Journal d'utilisation de l'IA : `AI_LOG.md` (ChatGPT et Claude ; Copilot non utilisé).

### Choix d'architecture

- Séparation des responsabilités entre logique métier, persistance des données et interfaces utilisateur.
- Tests automatisés des règles métier, de l'import du backlog, de l'export et de la sauvegarde.
- Intégration continue avec GitHub Actions.

### Limites et vérifications complémentaires

- Les tests automatisés couvrent les principaux cas de sauvegarde, de reprise et d'export.
- Certains scénarios d'interaction avec l'interface graphique, notamment la reprise complète après une pause café, nécessitent des vérifications manuelles complémentaires.
- Le comportement du backlog vide et certains cas limites d'utilisation restent à vérifier.
- Les vérifications manuelles de l'interface Tkinter sont à consolider dans le rapport final.
