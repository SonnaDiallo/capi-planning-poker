import json

from src.core.models import Fonctionnalite

REGLES = ("stricte", "mediane")


class ErreurSauvegarde(Exception):
    """Sauvegarde absente, illisible ou invalide."""


def sauvegarder_partie(chemin, projet, regle, pseudos, fonctionnalites,
                       estimations, index):
    donnees = {
        "version": 1,
        "projet": projet,
        "regle": regle,
        "pseudos": pseudos,
        "index": index,
        "estimations": estimations,
        "fonctionnalites": [{"id": f.id, "titre": f.titre} for f in fonctionnalites],
    }
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=2)


def charger_partie(chemin):
    try:
        with open(chemin, encoding="utf-8") as fichier:
            donnees = json.load(fichier)
    except FileNotFoundError:
        raise ErreurSauvegarde(f"Fichier introuvable : {chemin}")
    except json.JSONDecodeError:
        raise ErreurSauvegarde("Le fichier n'est pas un JSON valide.")

    try:
        partie = {
            "projet": donnees["projet"],
            "regle": donnees["regle"],
            "pseudos": donnees["pseudos"],
            "index": donnees["index"],
            "estimations": donnees["estimations"],
            "fonctionnalites": [
                Fonctionnalite(f["id"], f["titre"]) for f in donnees["fonctionnalites"]
            ],
        }
    except (KeyError, TypeError):
        raise ErreurSauvegarde("Structure de sauvegarde invalide.")

    if partie["regle"] not in REGLES:
        raise ErreurSauvegarde(f"Règle inconnue : {partie['regle']}")
    if not 0 <= partie["index"] < len(partie["fonctionnalites"]):
        raise ErreurSauvegarde("Progression incohérente avec le backlog.")
    return partie