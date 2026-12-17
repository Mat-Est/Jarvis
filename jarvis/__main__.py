"""Point d'entrée : python -m jarvis <commande>."""

import argparse
import sys

from jarvis import __version__, bench, chat
from jarvis.config import ErreurConfig, charger
from jarvis.core.llm import LLM, ErreurLLM


def analyser(arguments: list[str] | None = None) -> argparse.Namespace:
    """Lit la ligne de commande."""
    parseur = argparse.ArgumentParser(prog="jarvis", description="Assistant IA local.")
    parseur.add_argument("--version", action="version", version=f"Jarvis {__version__}")
    parseur.add_argument("--profil", choices=["leger", "performant"], help="profil à utiliser")
    sous = parseur.add_subparsers(dest="commande")
    sous.add_parser("chat", help="discuter dans le terminal (par défaut)")
    sous.add_parser("bench", help="mesurer la vitesse du modèle sur ce PC")
    sous.add_parser("decharger", help="retirer le modèle de la VRAM (avant de jouer)")
    return parseur.parse_args(arguments)


def main(arguments: list[str] | None = None) -> int:
    """Lance la commande demandée et renvoie le code de sortie."""
    args = analyser(arguments)
    try:
        llm = LLM(charger(profil=args.profil))
        if args.commande == "bench":
            bench.lancer(llm)
        elif args.commande == "decharger":
            llm.decharger()
            print(f"Modèle {llm.config.modele} retiré de la VRAM.")
        else:
            chat.boucle_chat(llm)
    except (ErreurConfig, ErreurLLM) as erreur:
        print(f"⚠️  {erreur}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
