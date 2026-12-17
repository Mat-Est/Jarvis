"""Mesure de la vitesse du modèle sur ce PC : python -m jarvis bench."""

from collections.abc import Callable
from dataclasses import dataclass
from statistics import mean

from jarvis.core.llm import LLM

QUESTIONS = [
    "Présente-toi en trois phrases.",
    "Explique simplement ce qu'est une analyse en composantes principales.",
    "Donne trois conseils pour bien réviser un partiel.",
]


@dataclass(frozen=True)
class Resultat:
    """Résultat d'une mesure."""

    modele: str
    vitesses: list[float]
    chargement_s: float
    part_vram: float | None

    @property
    def vitesse_moyenne(self) -> float:
        """Tokens par seconde, en moyenne."""
        return mean(self.vitesses) if self.vitesses else 0.0


def mesurer(llm: LLM, questions: list[str] = QUESTIONS) -> Resultat:
    """Pose chaque question au modèle et relève la vitesse de génération."""
    vitesses, chargement = [], 0.0
    for i, question in enumerate(questions):
        messages = [{"role": "user", "content": question}]
        for morceau in llm.discuter(messages):
            if morceau.fini:
                vitesses.append(morceau.tokens_par_seconde)
                if i == 0:
                    chargement = morceau.chargement_s
    charges = [m for m in llm.modeles_charges() if m.nom == llm.config.modele]
    part_vram = charges[0].part_vram if charges else None
    return Resultat(llm.config.modele, vitesses, chargement, part_vram)


def rapport(resultat: Resultat) -> str:
    """Met en forme le résultat pour le terminal."""
    lignes = [
        f"Modèle            : {resultat.modele}",
        f"Vitesse moyenne   : {resultat.vitesse_moyenne:.1f} tokens/s",
        "Par question      : " + ", ".join(f"{v:.1f}" for v in resultat.vitesses),
        f"Chargement initial: {resultat.chargement_s:.1f} s",
    ]
    if resultat.part_vram is not None:
        lignes.append(f"Part en VRAM      : {resultat.part_vram:.0%}")
        if resultat.part_vram < 1:
            lignes.append(
                "⚠️  Le modèle déborde de la VRAM : une partie tourne sur le CPU (plus lent)."
            )
    return "\n".join(lignes)


def lancer(llm: LLM, ecrire: Callable[[str], None] = print) -> Resultat:
    """Mesure puis affiche le rapport."""
    ecrire(f"Mesure de {llm.config.modele} ({len(QUESTIONS)} questions)…")
    resultat = mesurer(llm)
    ecrire(rapport(resultat))
    return resultat
