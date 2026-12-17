from jarvis.chat import MAX_ECHANGES, Conversation, boucle_chat
from jarvis.core.llm import LLM
from tests.fakes import FauxOllama


def lancer(llm, entrees):
    """Joue une session de chat avec des entrées préparées et renvoie tout l'affichage."""
    file = iter(entrees)
    sortie = []

    def lire(_invite):
        try:
            return next(file)
        except StopIteration:
            raise EOFError from None

    boucle_chat(llm, lire=lire, ecrire=sortie.append)
    return "".join(sortie)


def test_reponse_en_streaming(config):
    affichage = lancer(LLM(config, FauxOllama(morceaux=["Bon", "jour"])), ["Salut"])
    assert "Jarvis : Bonjour" in affichage


def test_historique_envoye_au_modele(config):
    faux = FauxOllama(morceaux=["ok"])
    lancer(LLM(config, faux), ["Je m'appelle Mateo", "Comment je m'appelle ?"])
    messages = faux.appels[-1][1]["messages"]
    assert messages[0]["role"] == "system"
    assert [m["role"] for m in messages[1:]] == ["user", "assistant", "user"]
    assert messages[1]["content"] == "Je m'appelle Mateo"


def test_commande_effacer(config):
    faux = FauxOllama(morceaux=["ok"])
    lancer(LLM(config, faux), ["Bonjour", "/effacer", "Re"])
    messages = faux.appels[-1][1]["messages"]
    assert len(messages) == 2  # système + « Re »


def test_commande_quitter_arrete_la_boucle(config):
    faux = FauxOllama()
    affichage = lancer(LLM(config, faux), ["/quitter", "jamais lu"])
    assert "À bientôt" in affichage
    assert faux.appels == []


def test_erreur_affichee_sans_casser_la_boucle(config):
    faux = FauxOllama(erreur=ConnectionError("refusé"))
    affichage = lancer(LLM(config, faux), ["Salut", "/vitesse"])
    assert "injoignable" in affichage
    assert "Dernière réponse" in affichage


def test_vitesse_mesuree(config):
    affichage = lancer(LLM(config, FauxOllama()), ["Salut", "/vitesse"])
    assert "20.0 tokens/s" in affichage


def test_historique_limite():
    conversation = Conversation(systeme="s")
    for i in range(MAX_ECHANGES * 3):
        conversation.ajouter("user", str(i))
    assert len(conversation.echanges) == 2 * MAX_ECHANGES
    assert conversation.echanges[-1]["content"] == str(MAX_ECHANGES * 3 - 1)
