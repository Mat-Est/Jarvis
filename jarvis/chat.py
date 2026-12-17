"""Discussion avec Jarvis dans le terminal : python -m jarvis chat."""

import sys
from collections.abc import Callable
from dataclasses import dataclass, field

from jarvis.core.llm import LLM, ErreurLLM, Message
from jarvis.core.prompts import prompt_systeme

MAX_ECHANGES = 20  # échanges gardés dans l'historique (le contexte du modèle est limité)

AIDE = """Commandes :
  /aide      afficher cette aide
  /effacer   oublier la conversation en cours
  /vitesse   vitesse de la dernière réponse
  /quitter   quitter (ou Ctrl+C)"""


@dataclass
class Conversation:
    """Historique de la discussion, avec le prompt système en tête."""

    systeme: str = field(default_factory=prompt_systeme)
    echanges: list[dict[str, str]] = field(default_factory=list)

    def messages(self) -> list[Message]:
        """Messages à envoyer au modèle."""
        return [{"role": "system", "content": self.systeme}, *self.echanges]

    def ajouter(self, role: str, contenu: str) -> None:
        """Ajoute un message et oublie les plus anciens au-delà de MAX_ECHANGES."""
        self.echanges.append({"role": role, "content": contenu})
        surplus = len(self.echanges) - 2 * MAX_ECHANGES
        if surplus > 0:
            del self.echanges[:surplus]

    def annuler_dernier(self) -> None:
        """Retire le dernier message (utile si le modèle n'a pas pu répondre)."""
        if self.echanges:
            self.echanges.pop()

    def effacer(self) -> None:
        """Repart d'une conversation vide."""
        self.echanges.clear()


def _ecrire(texte: str) -> None:
    sys.stdout.write(texte)
    sys.stdout.flush()


def repondre(llm: LLM, conversation: Conversation, ecrire: Callable[[str], None]) -> float:
    """Affiche la réponse en streaming, l'ajoute à l'historique et renvoie la vitesse."""
    texte, vitesse, annonce_reflexion = [], 0.0, False
    ecrire("Jarvis : ")
    for morceau in llm.discuter(conversation.messages()):
        if morceau.reflexion and not annonce_reflexion:
            ecrire("(réflexion…) ")
            annonce_reflexion = True
        if morceau.texte:
            ecrire(morceau.texte)
            texte.append(morceau.texte)
        if morceau.fini:
            vitesse = morceau.tokens_par_seconde
    ecrire("\n")
    conversation.ajouter("assistant", "".join(texte))
    return vitesse


def boucle_chat(
    llm: LLM,
    lire: Callable[[str], str] = input,
    ecrire: Callable[[str], None] = _ecrire,
) -> None:
    """Boucle de discussion : lit une question, affiche la réponse, recommence."""
    conversation = Conversation()
    vitesse = 0.0
    ecrire(f"Jarvis ({llm.config.modele}, profil {llm.config.profil}). /aide pour l'aide.\n")
    while True:
        try:
            question = lire("Toi : ").strip()
        except (EOFError, KeyboardInterrupt):
            ecrire("\nÀ bientôt !\n")
            return
        if not question:
            continue
        commande = question.lower()
        if commande in {"/quitter", "/q", "quitter", "exit"}:
            ecrire("À bientôt !\n")
            return
        if commande == "/aide":
            ecrire(AIDE + "\n")
            continue
        if commande == "/effacer":
            conversation.effacer()
            ecrire("Conversation effacée.\n")
            continue
        if commande == "/vitesse":
            ecrire(f"Dernière réponse : {vitesse:.1f} tokens/s\n")
            continue
        conversation.ajouter("user", question)
        try:
            vitesse = repondre(llm, conversation, ecrire)
        except ErreurLLM as erreur:
            conversation.annuler_dernier()
            ecrire(f"\n⚠️  {erreur}\n")
        except KeyboardInterrupt:
            conversation.annuler_dernier()
            ecrire("\n(réponse interrompue)\n")
