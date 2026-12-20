import json


def exporter_estimations(chemin, projet, regle, fonctionnalites, estimations):
    donnees = {
        "projet": projet,
        "regle": regle,
        "estimations": [
            {"id": f.id, "titre": f.titre, "difficulte": estimations[f.id]}
            for f in fonctionnalites
        ],
    }
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=2)