from types import SimpleNamespace

import pytest

from jarvis.bench import Resultat, mesurer, rapport
from jarvis.core.llm import LLM
from tests.fakes import FauxOllama


def test_mesure_vitesse_et_vram(config):
    modele = SimpleNamespace(model="modele-test", name="", size=100, size_vram=100)
    faux = FauxOllama(modeles=[modele])
    resultat = mesurer(LLM(config, faux), ["a", "b"])
    assert resultat.vitesses == [20.0, 20.0]
    assert resultat.vitesse_moyenne == pytest.approx(20.0)
    assert resultat.part_vram == 1.0


def test_rapport_signale_le_debordement_de_vram():
    texte = rapport(Resultat("gros", [5.0], 3.0, part_vram=0.6))
    assert "60%" in texte
    assert "déborde" in texte


def test_rapport_sans_debordement():
    texte = rapport(Resultat("petit", [80.0], 1.0, part_vram=1.0))
    assert "déborde" not in texte
    assert "80.0 tokens/s" in texte
