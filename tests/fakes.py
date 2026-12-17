"""Faux client Ollama pour tester sans réseau ni modèle."""

from types import SimpleNamespace


def reponse(texte="", reflexion="", fini=False, tokens=0, duree_ns=0, chargement_ns=0):
    return SimpleNamespace(
        message=SimpleNamespace(content=texte, thinking=reflexion),
        done=fini,
        eval_count=tokens,
        eval_duration=duree_ns,
        load_duration=chargement_ns,
    )


class FauxOllama:
    """Imite ollama.Client : renvoie des réponses préparées et note les appels."""

    def __init__(self, morceaux=("Bonjour", " Mateo"), erreur=None, modeles=()):
        self.morceaux = list(morceaux)
        self.erreur = erreur
        self.modeles = list(modeles)
        self.appels = []

    def chat(self, **kwargs):
        self.appels.append(("chat", kwargs))
        if self.erreur:
            raise self.erreur
        sortie = [reponse(texte=m) for m in self.morceaux]
        sortie.append(reponse(fini=True, tokens=40, duree_ns=2_000_000_000))
        return iter(sortie)

    def generate(self, **kwargs):
        self.appels.append(("generate", kwargs))
        if self.erreur:
            raise self.erreur

    def ps(self):
        if self.erreur:
            raise self.erreur
        return SimpleNamespace(models=self.modeles)

    def list(self):
        if self.erreur:
            raise self.erreur
        return SimpleNamespace(models=[])
