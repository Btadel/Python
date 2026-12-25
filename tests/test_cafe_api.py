import importlib.util
import os
from pathlib import Path

import pytest

DOSSIER = Path(__file__).resolve().parent.parent / "cafe-api" / "cafe-api"


@pytest.fixture(scope="module")
def cafe():
    ancien = os.getcwd()
    os.chdir(DOSSIER)
    try:
        spec = importlib.util.spec_from_file_location("cafe_api", DOSSIER / "cafe-api.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        yield module
    finally:
        os.chdir(ancien)


def test_authentification(cafe):
    assert cafe.validation_utilisateur("30000003", "crPass_03") == (True, "staff")
    assert cafe.validation_utilisateur("30000003", "mauvais") == (False, None)


def test_prix_items_imbriques(cafe):
    assert cafe.trouver_prix(cafe.menu, 1) == pytest.approx(2.20)  # boisson > chaude > cafe
    assert cafe.trouver_prix(cafe.menu, 12) == pytest.approx(2.20)  # boisson > froide
    assert cafe.trouver_prix(cafe.menu, 999) == 0


def test_detection_requetes(cafe):
    assert cafe.detect_id("get /api/menu/items/12") == 12
    assert cafe.detect_id("get /api/menu/items/") is None
    assert cafe.detect_categorie("get /api/menu/fruit/items") == "fruit"
    assert cafe.detect_id_valeur("put /api/menu/items/3 disponible=0") == (3, 0)


def test_commande_enregistree(cafe, tmp_path, monkeypatch, capsys):
    (tmp_path / "commandes.csv").write_text("1| 30000004 | 3x1 | 2023-04-03 | 2.60\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    assert cafe.request_("post /api/commandes 1x2 3x1", cafe.menu, "30000001", "public")
    assert "7.00" in capsys.readouterr().out
    derniere = (tmp_path / "commandes.csv").read_text(encoding="utf-8").splitlines()[-1]
    assert derniere.startswith("2|30000001|1x2, 3x1|")


def test_historique_reserve_au_personnel(cafe, monkeypatch):
    monkeypatch.chdir(DOSSIER)
    assert not cafe.request_("get /api/commandes", cafe.menu, "30000001", "public")
    assert cafe.request_("get /api/commandes", cafe.menu, "30000003", "staff")
