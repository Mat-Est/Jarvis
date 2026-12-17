from pathlib import Path

import pytest

from jarvis.config import FICHIER_EXEMPLE, ErreurConfig, charger, depuis_dict

BASE = {
    "profil": "leger",
    "ollama": {"hote": "http://localhost:11434", "keep_alive": "10m"},
    "profils": {
        "leger": {"modele": "petit", "contexte": 2048, "reflexion": False},
        "performant": {"modele": "gros", "contexte": 8192, "voix": True},
    },
}


def test_profil_par_defaut_du_fichier():
    config = depuis_dict(BASE)
    assert config.profil == "leger"
    assert config.modele == "petit"
    assert config.contexte == 2048
    assert config.keep_alive == "10m"


def test_profil_force_en_parametre():
    config = depuis_dict(BASE, profil="performant")
    assert config.modele == "gros"
    assert config.voix is True


def test_profil_inconnu():
    with pytest.raises(ErreurConfig, match="Profil inconnu"):
        depuis_dict(BASE, profil="turbo")


def test_modele_manquant():
    donnees = {**BASE, "profils": {"leger": {"contexte": 1024}}}
    with pytest.raises(ErreurConfig, match="manquant"):
        depuis_dict(donnees)


@pytest.mark.parametrize("hote", ["http://127.0.0.1:11434", "http://[::1]:11434"])
def test_hotes_locaux_acceptes(hote):
    donnees = {**BASE, "ollama": {"hote": hote}}
    assert depuis_dict(donnees).hote == hote


@pytest.mark.parametrize("hote", ["http://192.168.1.20:11434", "https://ollama.example.com"])
def test_hote_distant_refuse(hote):
    donnees = {**BASE, "ollama": {"hote": hote}}
    with pytest.raises(ErreurConfig, match="local"):
        depuis_dict(donnees)


def test_fichier_exemple_valide():
    for profil in ("leger", "performant"):
        config = charger(FICHIER_EXEMPLE, profil)
        assert config.modele


def test_fichier_absent(tmp_path: Path):
    with pytest.raises(ErreurConfig, match="introuvable"):
        charger(tmp_path / "absent.yaml")
