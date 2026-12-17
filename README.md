# Jarvis

> Assistant IA personnel, **local et léger**, pour Windows 11.

Un orbe animé apparaît d'une touche. On lui écrit (ou on lui parle) et il répond grâce à un
**modèle de langage qui tourne sur le PC** via [Ollama] : aucune conversation ne part dans le cloud.

**Statut :** phase 1, discussion en terminal avec un modèle local.

## Ce que Jarvis saura faire
- 💬 Discuter en français, en streaming
- 📧 Lire et résumer les mails Gmail (lecture seule, brouillons uniquement)
- 📰 Donner l'actualité avec ses sources (RSS Google Actualités)
- 🌦️ Donner la météo (Open-Meteo)
- 🖥️ Faire des tâches simples sur le PC : infos système, ouvrir une appli, ranger des fichiers, notes, rappels
- 🎙️ Écouter et parler, entièrement en local (phase 6)

## Installation (Windows 11)
1. Installer [Python 3.12](https://www.python.org/downloads/) (cocher « Add to PATH ») et [Ollama](https://ollama.com/download).
2. Récupérer le projet et créer l'environnement :
   ```bash
   git clone https://github.com/Mat-Est/jarvis.git Jarvis
   cd Jarvis
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Télécharger le modèle (voir [docs/MODELES.md](docs/MODELES.md)) :
   ```bash
   ollama pull qwen3:8b
   ```
4. Optionnel : copier `config.example.yaml` en `config.yaml` pour changer les réglages.

## Utilisation
| Commande | Effet |
|---|---|
| `python -m jarvis chat` | discuter dans le terminal (réponses en streaming) |
| `python -m jarvis bench` | mesurer la vitesse du modèle sur ce PC |
| `python -m jarvis decharger` | retirer le modèle de la VRAM avant de jouer |
| `python -m jarvis --profil leger chat` | utiliser le profil léger |

## Développement
```bash
pip install -r requirements-dev.txt
ruff check .
pytest
```
Les tests n'ont besoin ni d'Internet ni d'Ollama (faux client Ollama).

## Pourquoi cette bibliothèque ?
| Bibliothèque | Raison |
|---|---|
| `ollama` | client officiel d'Ollama : streaming, appels d'outils, `keep_alive` |
| `pyyaml` | lire `config.yaml`, plus lisible à la main que du JSON |
| `httpx` | déjà utilisée par `ollama` ; importée pour reconnaître les erreurs réseau |
| `pytest`, `ruff` | tests et qualité du code (développement uniquement) |

## Documentation
Tout est dans [`docs/`](docs/README.md).

[Ollama]: https://ollama.com
