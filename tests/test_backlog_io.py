
import pytest

from src.persistence.backlog_io import charger_backlog, ErreurBacklog


def test_CA_02_1_fichier_backlog_json_invalide(tmp_path):
    # Un fichier JSON mal formé doit être refusé.
    fichier = tmp_path / "backlog_invalide.json"
    fichier.write_text("{json invalide", encoding="utf-8")

    with pytest.raises(ErreurBacklog):
        charger_backlog(fichier)
