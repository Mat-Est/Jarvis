"""Lecture de config.yaml et application du profil choisi."""

from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import yaml

RACINE = Path(__file__).resolve().parent.parent
FICHIER_CONFIG = RACINE / "config.yaml"
FICHIER_EXEMPLE = RACINE / "config.example.yaml"
HOTES_LOCAUX = {"localhost", "127.0.0.1", "::1"}


class ErreurConfig(Exception):
    """Configuration absente ou invalide."""


@dataclass(frozen=True)
class Config:
    """Réglages effectifs de Jarvis, une fois le profil appliqué."""

    profil: str
    hote: str
    keep_alive: str
    modele: str
    contexte: int
    reflexion: bool | None
    voix: bool
    animations: str


def _verifier_hote_local(hote: str) -> str:
    """Refuse toute adresse Ollama qui n'est pas sur la machine (règle de sécurité n° 7)."""
    nom = urlparse(hote).hostname
    if nom not in HOTES_LOCAUX:
        raise ErreurConfig(f"Ollama doit rester local, adresse refusée : {hote}")
    return hote


def depuis_dict(donnees: dict[str, Any], profil: str | None = None) -> Config:
    """Construit la configuration à partir du contenu YAML déjà lu."""
    nom_profil = profil or donnees.get("profil", "performant")
    profils = donnees.get("profils") or {}
    if nom_profil not in profils:
        disponibles = ", ".join(sorted(profils)) or "aucun"
        raise ErreurConfig(f"Profil inconnu : {nom_profil} (disponibles : {disponibles})")
    p = profils[nom_profil]
    ollama = donnees.get("ollama") or {}
    try:
        return Config(
            profil=nom_profil,
            hote=_verifier_hote_local(str(ollama.get("hote", "http://localhost:11434"))),
            keep_alive=str(ollama.get("keep_alive", "30m")),
            modele=str(p["modele"]),
            contexte=int(p.get("contexte", 4096)),
            reflexion=p.get("reflexion", False),
            voix=bool(p.get("voix", False)),
            animations=str(p.get("animations", "simplifiees")),
        )
    except KeyError as erreur:
        raise ErreurConfig(f"Réglage manquant dans le profil {nom_profil} : {erreur}") from None


def charger(chemin: Path | None = None, profil: str | None = None) -> Config:
    """Charge config.yaml (ou, à défaut, config.example.yaml) et applique le profil."""
    if chemin is None:
        chemin = FICHIER_CONFIG if FICHIER_CONFIG.exists() else FICHIER_EXEMPLE
    if not chemin.exists():
        raise ErreurConfig(f"Fichier de configuration introuvable : {chemin}")
    with chemin.open(encoding="utf-8") as f:
        donnees = yaml.safe_load(f) or {}
    return depuis_dict(donnees, profil)
