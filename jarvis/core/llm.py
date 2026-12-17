"""Client Ollama : discussion en streaming, déchargement de la VRAM, état du modèle."""

from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass

import httpx
import ollama

from jarvis.config import Config

Message = Mapping[str, str]

# En streaming, la bibliothèque ollama ne convertit pas toujours les erreurs réseau :
# on attrape donc aussi les erreurs de transport de httpx (Ollama éteint, port fermé…).
ERREURS_RESEAU = (ConnectionError, httpx.TransportError)


class ErreurLLM(Exception):
    """Ollama est injoignable ou a renvoyé une erreur."""


@dataclass(frozen=True)
class Morceau:
    """Un morceau de réponse reçu en streaming."""

    texte: str = ""
    reflexion: str = ""
    fini: bool = False
    tokens: int = 0
    duree_s: float = 0.0
    chargement_s: float = 0.0

    @property
    def tokens_par_seconde(self) -> float:
        """Vitesse de génération (0 si inconnue)."""
        return self.tokens / self.duree_s if self.duree_s else 0.0


@dataclass(frozen=True)
class EtatModele:
    """Modèle chargé en mémoire, d'après Ollama."""

    nom: str
    taille_octets: int
    vram_octets: int

    @property
    def part_vram(self) -> float:
        """Part du modèle en VRAM (1.0 = entièrement sur la carte graphique)."""
        return self.vram_octets / self.taille_octets if self.taille_octets else 0.0


def _ns_en_s(valeur: int | None) -> float:
    return (valeur or 0) / 1e9


class LLM:
    """Accès au modèle local via Ollama."""

    def __init__(self, config: Config, client: ollama.Client | None = None) -> None:
        self.config = config
        self.client = client if client is not None else ollama.Client(host=config.hote)

    def discuter(self, messages: Sequence[Message]) -> Iterator[Morceau]:
        """Envoie la conversation et renvoie la réponse morceau par morceau."""
        try:
            flux = self.client.chat(
                model=self.config.modele,
                messages=list(messages),
                stream=True,
                think=self.config.reflexion,
                keep_alive=self.config.keep_alive,
                options={"num_ctx": self.config.contexte},
            )
            for reponse in flux:
                message = reponse.message
                yield Morceau(
                    texte=message.content or "",
                    reflexion=message.thinking or "",
                    fini=bool(reponse.done),
                    tokens=reponse.eval_count or 0,
                    duree_s=_ns_en_s(reponse.eval_duration),
                    chargement_s=_ns_en_s(reponse.load_duration),
                )
        except ollama.ResponseError as erreur:
            raise ErreurLLM(f"Ollama a répondu une erreur : {erreur.error}") from erreur
        except ERREURS_RESEAU as erreur:
            raise ErreurLLM(
                f"Ollama est injoignable sur {self.config.hote}. Est-il lancé ?"
            ) from erreur

    def decharger(self) -> None:
        """Retire le modèle de la VRAM tout de suite (keep_alive = 0)."""
        try:
            self.client.generate(model=self.config.modele, keep_alive=0)
        except (ollama.ResponseError, *ERREURS_RESEAU) as erreur:
            raise ErreurLLM(f"Impossible de décharger le modèle : {erreur}") from erreur

    def modeles_charges(self) -> list[EtatModele]:
        """Liste les modèles actuellement chargés en mémoire par Ollama."""
        try:
            reponse = self.client.ps()
        except ERREURS_RESEAU as erreur:
            raise ErreurLLM(f"Ollama est injoignable sur {self.config.hote}.") from erreur
        return [
            EtatModele(
                nom=m.model or m.name or "", taille_octets=m.size or 0, vram_octets=m.size_vram or 0
            )
            for m in reponse.models
        ]

    def est_disponible(self) -> bool:
        """Vrai si Ollama répond."""
        try:
            self.client.list()
        except (ollama.ResponseError, *ERREURS_RESEAU):
            return False
        return True
