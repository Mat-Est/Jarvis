from types import SimpleNamespace

import httpx
import ollama
import pytest

from jarvis.core.llm import LLM, ErreurLLM
from tests.fakes import FauxOllama


def test_streaming_assemble_les_morceaux(config):
    llm = LLM(config, FauxOllama(morceaux=["Bon", "jour"]))
    morceaux = list(llm.discuter([{"role": "user", "content": "Salut"}]))
    assert "".join(m.texte for m in morceaux) == "Bonjour"
    assert morceaux[-1].fini
    assert morceaux[-1].tokens_par_seconde == pytest.approx(20.0)


def test_parametres_envoyes_a_ollama(config):
    faux = FauxOllama()
    list(LLM(config, faux).discuter([{"role": "user", "content": "x"}]))
    _, kwargs = faux.appels[0]
    assert kwargs["model"] == "modele-test"
    assert kwargs["stream"] is True
    assert kwargs["think"] is False
    assert kwargs["keep_alive"] == "5m"
    assert kwargs["options"] == {"num_ctx": 2048}


def test_ollama_injoignable(config):
    llm = LLM(config, FauxOllama(erreur=ConnectionError("refusé")))
    with pytest.raises(ErreurLLM, match="injoignable"):
        list(llm.discuter([]))
    assert llm.est_disponible() is False


def test_erreur_ollama(config):
    llm = LLM(config, FauxOllama(erreur=ollama.ResponseError("model not found", 404)))
    with pytest.raises(ErreurLLM, match="model not found"):
        list(llm.discuter([]))


def test_decharger_utilise_keep_alive_zero(config):
    faux = FauxOllama()
    LLM(config, faux).decharger()
    assert faux.appels == [("generate", {"model": "modele-test", "keep_alive": 0})]


def test_part_en_vram(config):
    modele = SimpleNamespace(model="modele-test", name="", size=8_000, size_vram=6_000)
    etats = LLM(config, FauxOllama(modeles=[modele])).modeles_charges()
    assert etats[0].part_vram == pytest.approx(0.75)


def test_disponible(config):
    assert LLM(config, FauxOllama()).est_disponible() is True


def test_ollama_injoignable_en_streaming(config):
    """En streaming, la bibliothèque ollama laisse passer httpx.ConnectError."""
    llm = LLM(config, FauxOllama(erreur=httpx.ConnectError("Connection refused")))
    with pytest.raises(ErreurLLM, match="injoignable"):
        list(llm.discuter([]))
    with pytest.raises(ErreurLLM):
        llm.decharger()
    assert llm.est_disponible() is False
