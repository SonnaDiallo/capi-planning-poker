
from statistics import median


def verifier_tour(votes, tour, regle):
    if not votes:
        return {"valide": False, "action": "revote"}

    # Gestion de la pause café
    if sum(1 for v in votes if v == "cafe") == 1:
        return {"valide": False, "action": "reprendre"}

    premier = votes[0]
    identiques = all(v == premier for v in votes)

    # Premier tour : unanimité obligatoire
    if tour == 1:
        return {
            "valide": identiques,
            "valeur": premier if identiques else None,
            "action": "valide" if identiques else "revote",
        }

    # Deuxième tour en mode strict : unanimité obligatoire
    if tour == 2 and regle == "stricte":
        return {
            "valide": identiques,
            "valeur": premier if identiques else None,
            "action": "valide" if identiques else "revote",
        }

    # Deuxième tour en mode médiane
    if tour == 2 and regle == "mediane":
        valeur = median(votes)
        return {
            "valide": True,
            "valeur": valeur,
            "action": "valide",
        }

    return {"valide": False, "action": "revote"}
