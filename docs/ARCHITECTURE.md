# Architecture de Jarvis

> Architecture **cible** : elle sera construite phase par phase (voir [FEUILLE_DE_ROUTE.md](FEUILLE_DE_ROUTE.md)).

## Principes
1. **Tout tourne sur le PC.** Le modèle est servi par Ollama sur `localhost:11434`. Jarvis n'ouvre aucun port.
2. **Un outil = un fichier.** Chaque outil (`jarvis/tools/*.py`) se teste seul, sans réseau.
3. **Le modèle propose, le code dispose.** Le modèle choisit un outil ; le code valide les paramètres,
   vérifie le niveau de risque, demande confirmation si besoin, puis exécute.
4. **L'interface est séparée de la logique.** L'orbe ne fait qu'afficher ; la machine à états
   (`ui/state.py`) et l'agent (`core/agent.py`) se testent sans fenêtre.

## Les modules

| Dossier | Rôle |
|---|---|
| `jarvis/__main__.py` | Point d'entrée : `python -m jarvis chat \| orbe \| briefing \| doctor` |
| `jarvis/config.py` | Lit `config.yaml` et `.env`, applique le profil `leger` ou `performant` |
| `jarvis/core/llm.py` | Client Ollama : chat, streaming, appels d'outils, `keep_alive` |
| `jarvis/core/agent.py` | Boucle question → outils → réponse |
| `jarvis/core/registry.py` | Catalogue des outils (nom, description, schéma, niveau de risque) |
| `jarvis/core/confirm.py` | Demande de confirmation avant une action qui modifie quelque chose |
| `jarvis/core/prompts.py` | Prompt système (personnalité, règles de sécurité) |
| `jarvis/core/memory.py` | SQLite : conversations, faits retenus, notes, tâches, rappels |
| `jarvis/tools/` | Les outils (système, applis, fichiers, notes, rappels, presse-papiers, météo, actu, mails) |
| `jarvis/ui/` | Orbe (pywebview + HTML/CSS/JS), raccourcis globaux, icône de notification |
| `jarvis/voice/` | Reconnaissance (faster-whisper) et synthèse vocale (Piper), phase 6 |

## Vue d'ensemble

```mermaid
flowchart LR
    U([Moi]) -->|texte / voix| UI[Orbe<br/>pywebview]
    UI --> A[Agent<br/>core/agent.py]
    A <-->|chat + outils| L[Ollama<br/>localhost:11434]
    A --> R[Registre d'outils]
    R --> C{Risque ?}
    C -->|lecture| T[Outils]
    C -->|modification| K[Confirmation<br/>« oui » ?] --> T
    T --> PC[(PC : fichiers,<br/>applis, système)]
    T --> NET[(Internet : météo,<br/>RSS, Gmail IMAP)]
    A <--> M[(SQLite<br/>mémoire, notes,<br/>rappels)]
```

## Parcours d'une demande

Exemple : « Mets les fichiers .tmp de Téléchargements à la corbeille ».

```mermaid
sequenceDiagram
    actor Moi
    participant Agent
    participant Ollama
    participant Registre
    participant Fichiers as tools/files.py
    Moi->>Agent: « Mets les .tmp à la corbeille »
    Agent->>Ollama: message + liste des outils
    Ollama-->>Agent: appel files.corbeille(dossier="Téléchargements", motif="*.tmp")
    Agent->>Registre: valider paramètres + niveau de risque
    Registre-->>Agent: risque = modification, dossier autorisé
    Agent->>Moi: « 3 fichiers vont aller à la corbeille : … Confirmer ? »
    Moi->>Agent: oui
    Agent->>Fichiers: exécuter (send2trash)
    Fichiers-->>Agent: 3 fichiers envoyés à la corbeille
    Agent->>Ollama: résultat de l'outil
    Ollama-->>Moi: « C'est fait, 3 fichiers sont dans la corbeille. »
```

## Données stockées

| Donnée | Où | Remarque |
|---|---|---|
| Réglages | `config.yaml` | Non suivi par Git ; modèle fourni : `config.example.yaml` |
| Secrets (mot de passe d'application Gmail…) | `.env` | Non suivi par Git ; modèle fourni : `.env.example` |
| Conversations, faits retenus, notes, tâches, rappels | Fichier SQLite local | Module standard `sqlite3`, aucun serveur |
| Journaux | `logs/` avec rotation | Jamais de secret ni de mail complet |
| Cache actu / météo | Mémoire vive | Quelques minutes, pour éviter de recharger les flux |

## Gestion de la VRAM
Quand Jarvis passe à l'état **éteint**, il demande à Ollama de décharger le modèle
(`keep_alive: 0`). La VRAM est alors libérée pour les jeux. Au réveil, le modèle est rechargé
(quelques secondes).
