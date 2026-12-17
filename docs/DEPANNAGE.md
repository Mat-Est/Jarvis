# Dépannage et debug

> Guide vivant : chaque problème rencontré pendant le développement y sera ajouté avec sa solution.
> La commande `python -m jarvis doctor` (phase 7) automatisera ces vérifications.

## Ollama

| Symptôme | Cause probable | Solution |
|---|---|---|
| « Connexion refusée » sur `localhost:11434` | Ollama n'est pas lancé | Lancer l'application Ollama, ou `ollama serve` dans un terminal |
| `model not found` | Modèle pas téléchargé | `ollama pull <modèle>` puis `ollama list` pour vérifier |
| Réponses très lentes | Le modèle déborde de la VRAM et passe en partie sur le CPU | `ollama ps` : regarder la colonne processeur ; passer au profil `leger` ou fermer les applis gourmandes en VRAM |
| Le jeu rame après avoir utilisé Jarvis | Le modèle est resté en VRAM | Appuyer sur F9 (éteint = déchargement) ; vérifier avec `ollama ps` |
| Le modèle n'appelle jamais les outils | Modèle sans support des outils | Choisir un modèle marqué « tools » sur ollama.com/library |
| Réponse qui commence par une longue réflexion | Mode « réflexion » activé | `reflexion: false` dans le profil de `config.yaml` |
| Erreur « does not support thinking » | Le modèle n'a pas de mode réflexion (ex. `llama3.1`) | `reflexion: null` dans le profil |
| `python -m jarvis chat` plantait avec `httpx.ConnectError` | Bug corrigé en phase 1 : en streaming, la bibliothèque `ollama` laisse passer l'erreur réseau de `httpx` | Corrigé : Jarvis affiche « Ollama est injoignable… » |

## Gmail (phase 3)

| Symptôme | Cause probable | Solution |
|---|---|---|
| `AUTHENTICATIONFAILED` | Mot de passe du compte utilisé au lieu d'un mot de passe d'application | Activer la validation en 2 étapes, puis créer un mot de passe d'application dans le compte Google |
| Pas de mot de passe d'application proposé | Validation en 2 étapes désactivée | L'activer d'abord |
| Le brouillon n'apparaît pas | Mauvais nom de dossier Brouillons (dépend de la langue du compte) | Jarvis devra repérer le dossier par son attribut IMAP `\Drafts` plutôt que par son nom |

## Raccourcis et orbe (phase 5)

| Symptôme | Cause probable | Solution |
|---|---|---|
| F8 ne fait rien | Jarvis n'est pas lancé, ou mode jeu actif en plein écran | Vérifier l'icône de notification ; quitter le plein écran |
| F8 ne marche pas dans un jeu | Mode jeu (voulu), ou le jeu capture le clavier | Normal ; sortir du jeu ou désactiver `mode_jeu` |
| L'orbe a un fond blanc au lieu de transparent | Transparence non gérée par le moteur web | À diagnostiquer en phase 5 (WebView2) |
| L'orbe consomme trop de CPU | Animations complètes | Profil `leger` (animations simplifiées) |

## Python et dépendances

| Symptôme | Solution |
|---|---|
| `ModuleNotFoundError` | Activer l'environnement virtuel (`.venv\Scripts\activate`) puis `pip install -r requirements.txt` |
| `python` ouvre le Microsoft Store | Installer Python 3.12 depuis python.org et cocher « Add to PATH » |

## Activer les journaux détaillés (prévu)
```yaml
journal:
  niveau: DEBUG           # INFO par défaut
```
Les journaux sont dans `logs/` et ne contiennent jamais de secret ni de mail complet.
