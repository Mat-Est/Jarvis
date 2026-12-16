# Les états de l'orbe

La logique vit dans `jarvis/ui/state.py`, **sans aucune interface**, pour pouvoir tester
toutes les transitions avec `pytest`.

## États principaux

| État | À l'écran | En arrière-plan |
|---|---|---|
| **Éteint** | rien | écoute des raccourcis + icône de notification ; modèle **déchargé** de la VRAM |
| **Veille** | petit orbe gris-bleu qui respire lentement | modèle gardé en mémoire ; Jarvis n'écoute pas |
| **Actif** | orbe lumineux + champ de saisie | Jarvis attend une demande |

## Transitions (touches par défaut)

```mermaid
stateDiagram-v2
    [*] --> Eteint
    Eteint --> Actif: F8 ou F9
    Actif --> Veille: F8
    Veille --> Actif: F8
    Actif --> Eteint: F9
    Veille --> Eteint: F9
```

| Depuis \ Touche | F8 | F9 |
|---|---|---|
| Éteint | Actif | Actif |
| Actif | Veille | Éteint |
| Veille | Actif | Éteint |

> Les touches se changent dans `config.yaml`. **À trancher :** le rôle de F10 demandé par Mateo
> (voir [PERSONNALISATION.md](PERSONNALISATION.md#raccourcis)).

## Sous-états de l'état Actif (animations)

| Sous-état | Animation |
|---|---|
| Attente | halo bleu, pulsation douce |
| Réflexion | rotation et ondulation pendant que le modèle travaille |
| Parle | vibration au rythme du texte (ou de la voix en phase 6) |
| Confirmation | orange + boutons « Oui / Non » |

## Mode jeu
Option de configuration : quand une application est en **plein écran**, les raccourcis sont ignorés
pour ne pas gêner en jeu.
