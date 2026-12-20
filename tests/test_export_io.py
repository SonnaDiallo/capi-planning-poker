
import json

from src.persistence.export_io import exporter_estimations
from src.core.models import Fonctionnalite


def test_CA_05_1_export_estimations_finales(tmp_path):
    # Un export fidèle garantit que l'équipe retrouve les décisions réellement validées.

    projet = "Projet Développement"
    regle = "mediane"

    fonctionnalites = [
        Fonctionnalite("F1", "Configuration de la partie"),
        Fonctionnalite("F2", "Gestion des utilisateurs"),
    ]

    estimations = {
        "F1": 5,
        "F2": 8
    }

    fichier = tmp_path / "export_final.json"

    exporter_estimations(
        fichier,
        projet,
        regle,
        fonctionnalites,
        estimations
    )

    # Sans UTF-8, les caractères accentués des titres risquent d'être altérés.
    contenu = fichier.read_text(encoding="utf-8")
    donnees = json.loads(contenu)

    assert donnees["projet"] == "Projet Développement"
    assert donnees["regle"] == "mediane"
    assert len(donnees["estimations"]) == 2

    assert donnees["estimations"][0]["id"] == "F1"
    assert donnees["estimations"][0]["titre"] == "Configuration de la partie"
    assert donnees["estimations"][0]["difficulte"] == 5

    assert donnees["estimations"][1]["id"] == "F2"
    assert donnees["estimations"][1]["titre"] == "Gestion des utilisateurs"
    assert donnees["estimations"][1]["difficulte"] == 8
