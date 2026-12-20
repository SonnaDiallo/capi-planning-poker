
import json
import pytest
from src.persistence.save_io import (
    sauvegarder_partie,
    charger_partie,
    ErreurSauvegarde,
)
from src.core.models import Fonctionnalite



def test_CA_06_2_reprise_partie_sans_perte(tmp_path):
    projet = "Planning Poker"
    regle = "mediane"
    pseudos = ["Joueur1", "Joueur2", "Joueur3"]

    fonctionnalites = [
        Fonctionnalite("F1", "Configuration"),
        Fonctionnalite("F2", "Import du backlog"),
    ]

    estimations = {"F1": 5}
    index = 1

    fichier = tmp_path / "sauvegarde.json"

    sauvegarder_partie(
        fichier, projet, regle, pseudos,
        fonctionnalites, estimations, index
    )

    partie = charger_partie(fichier)

    assert partie["projet"] == projet
    assert partie["regle"] == regle
    assert partie["pseudos"] == pseudos
    assert partie["index"] == index
    assert partie["estimations"] == {"F1": 5}
    assert len(partie["fonctionnalites"]) == 2

    assert partie["fonctionnalites"][0].id == "F1"
    assert partie["fonctionnalites"][0].titre == "Configuration"
    assert partie["fonctionnalites"][1].id == "F2"
    assert partie["fonctionnalites"][1].titre == "Import du backlog"


#########deuxieme tests


def test_CA_06_3_fichier_sauvegarde_json_invalide(tmp_path):
    # Un fichier corrompu ne doit pas provoquer un plantage imprévu de l'application.

    fichier = tmp_path / "sauvegarde_invalide.json"
    fichier.write_text("{json invalide", encoding="utf-8")

    with pytest.raises(ErreurSauvegarde):
        charger_partie(fichier)


def test_CA_06_4_fichier_sauvegarde_inexistant(tmp_path):
    # Une sauvegarde absente doit produire une erreur contrôlée.

    fichier = tmp_path / "inexistant.json"

    with pytest.raises(ErreurSauvegarde):
        charger_partie(fichier)


def test_CA_06_5_structure_sauvegarde_incomplete(tmp_path):
    donnees = {
        "version": 1,
        "projet": "Planning Poker",
        "pseudos": ["Joueur1", "Joueur2", "Joueur3"],
        "index": 0,
        "estimations": {},
        "fonctionnalites": [
            {"id": "F1", "titre": "Configuration"}
        ]
    }

    fichier = tmp_path / "sauvegarde_incomplete.json"
    fichier.write_text(json.dumps(donnees), encoding="utf-8")

    with pytest.raises(ErreurSauvegarde):
        charger_partie(fichier)


def test_CA_06_6_regle_validation_inconnue(tmp_path):
    donnees = {
        "version": 1,
        "projet": "Planning Poker",
        "regle": "moyenne",
        "pseudos": ["Joueur1", "Joueur2", "Joueur3"],
        "index": 0,
        "estimations": {},
        "fonctionnalites": [
            {"id": "F1", "titre": "Configuration"}
        ]
    }

    fichier = tmp_path / "sauvegarde_regle_inconnue.json"
    fichier.write_text(json.dumps(donnees), encoding="utf-8")

    with pytest.raises(ErreurSauvegarde):
        charger_partie(fichier)


def test_CA_06_7_index_progression_invalide(tmp_path):
    donnees = {
        "version": 1,
        "projet": "Planning Poker",
        "regle": "mediane",
        "pseudos": ["Joueur1", "Joueur2", "Joueur3"],
        "index": 2,
        "estimations": {},
        "fonctionnalites": [
            {"id": "F1", "titre": "Configuration"},
            {"id": "F2", "titre": "Import du backlog"}
        ]
    }

    fichier = tmp_path / "sauvegarde_index_invalide.json"
    fichier.write_text(json.dumps(donnees), encoding="utf-8")

    with pytest.raises(ErreurSauvegarde):
        charger_partie(fichier)

        

