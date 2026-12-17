import pytest

from jarvis import __main__ as point_entree


def test_chat_par_defaut():
    assert point_entree.analyser([]).commande is None


def test_profil_en_option():
    args = point_entree.analyser(["--profil", "leger", "bench"])
    assert args.profil == "leger"
    assert args.commande == "bench"


def test_profil_invalide_refuse():
    with pytest.raises(SystemExit):
        point_entree.analyser(["--profil", "turbo"])


def test_erreur_affichee_proprement(monkeypatch, capsys):
    def decharger_en_erreur(self):
        raise point_entree.ErreurLLM("Ollama est injoignable")

    monkeypatch.setattr(point_entree.LLM, "decharger", decharger_en_erreur)
    assert point_entree.main(["decharger"]) == 1
    assert "injoignable" in capsys.readouterr().err
