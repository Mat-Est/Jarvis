# Personnaliser Jarvis

Tous les réglages sont dans **`config.yaml`** (copie de `config.example.yaml`, créé en phase 1).
Les secrets vont dans **`.env`**.

> Les clés ci-dessous sont **prévisionnelles** : elles seront figées en phase 1, puis complétées
> à chaque phase.

## Profil
```yaml
profil: performant        # leger | performant
```

| | `leger` | `performant` |
|---|---|---|
| Modèle | petit (piste : `qwen3:4b`) | plus gros (piste : `qwen3:8b`) |
| Contexte | court | plus long |
| Voix | désactivée | possible |
| Animations | simplifiées | complètes |

Les noms de modèles seront vérifiés sur ollama.com/library et mesurés sur la RTX 3070 en phase 1.

## Modèle
```yaml
modele:
  reflexion: false        # mode « réflexion » du modèle : plus lent, parfois plus juste
  keep_alive_veille: 30m  # combien de temps garder le modèle en VRAM en veille
```

## Raccourcis
```yaml
raccourcis:
  basculer: f8            # Éteint → Actif, Actif ↔ Veille
  eteindre: f9            # → Éteint (ou réveil depuis Éteint)
  parler: f10             # piste, phase 6 : maintenir pour parler
  mode_jeu: true          # ignorer les raccourcis quand un jeu est en plein écran
```

**À trancher avec Mateo :** « lancer Jarvis juste en appuyant sur F10 ». Un raccourci global
ne marche que si un programme tourne déjà. Deux options :
1. un raccourci Windows (fichier `.lnk`) avec une touche de raccourci qui lance Jarvis ;
2. lancer Jarvis une fois à la main, puis F10 remplace F8.

## Dossiers et applications
```yaml
dossiers_autorises:
  - ~/Documents
  - ~/Downloads           # Téléchargements
applications:
  spotify: "spotify:"     # chemin ou commande exacte vérifiée en phase 2
  vscode: "code"
```
Si Documents est redirigé vers OneDrive, mettre le chemin réel.

## Météo et actualité
```yaml
meteo:
  ville: Lille
actualite:
  langue: fr
  pays: FR
  themes: []              # à remplir : ex. technologie, science, sport…
```

## Mails
```yaml
mails:
  boites:
    - nom: perso
      serveur: imap.gmail.com
      adresse_env: GMAIL_ADRESSE        # valeurs réelles dans .env
      mot_de_passe_env: GMAIL_MOT_DE_PASSE_APPLI
  prioritaires: []        # expéditeurs ou domaines importants
  mots_cles: []           # ex. examen, stage, partiel
```

## Personnalité
```yaml
personnalite:
  nom: Jarvis
  tutoiement: true        # à confirmer
  signature_brouillons: "Mateo"
```
