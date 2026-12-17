# CLAUDE.md — Projet Jarvis

> Mémoire du projet pour Claude Code. À relire au début de chaque session.
> Le cahier des charges complet est dans `PROMPT.md` (il fait foi).

## Le projet en bref
Jarvis est un assistant IA personnel, **local et léger**, pour le PC Windows 11 de Mateo
(Ryzen 7 5800X3D, RTX 3070 8 Go, écran 1080p). Un **orbe animé** (pywebview) apparaît avec **F8** ;
on lui écrit (voix en option) et il répond via un **modèle local Ollama** avec appels d'outils.
Il lit et résume les mails (lecture seule + brouillons), donne l'actualité (RSS Google Actualités),
la météo (Open-Meteo) et fait des tâches de base sur le PC.
Double objectif : outil du quotidien **et** projet portfolio GitHub (commits lisibles, tests, CI, README).

## État d'avancement
- Phase en cours : **1 — socle et Ollama** (branche `phase-1-socle`). Voir `docs/JOURNAL.md`.
  Reste à faire **sur le PC** : `ollama pull`, `python -m jarvis bench`, remplir `docs/MODELES.md`.
- Phases : 0 cadrage → 1 socle + Ollama (v0.1.0) → 2 agent + outils PC (v0.2.0) → 3 mails (v0.3.0)
  → 4 actualité + briefing (v0.4.0) → 5 orbe + F8/F9 (v0.5.0) → 6 voix, optionnelle (v0.6.0)
  → 7 finitions + portfolio (v1.0.0).
- **Une phase à la fois** ; à la fin : `ruff check .` + `pytest` verts, démo, résumé ≤ 5 lignes,
  puis **attendre le feu vert de Mateo**.

## Documentation
Index : `docs/README.md` (architecture, outils, sécurité, personnalisation, dépannage, décisions…).
Tenir ces fichiers à jour quand le code change ; ajouter chaque bug résolu à `docs/DEPANNAGE.md`.

## Conventions Git
- Dépôt GitHub `Jarvis` (privé) sur le compte **Mat-Est**.
- Identité des commits : `user.name "Mat-Est"`, `user.email "163597016+Mat-Est@users.noreply.github.com"`
  (à configurer avant le premier commit de chaque session).
- Petits commits, un changement logique chacun. Conventional Commits **en français** :
  `feat(mails): …`, `fix(orbe): …`, `test(news): …`. Types : feat, fix, test, docs, refactor, chore, ci, perf, style.
- Une branche par phase (`phase-1-socle`, `phase-2-outils-pc`, …) → PR → merge **avec commit de merge**
  (pas de squash) → tag `vX.Y.0` sur `main`.
- Jamais de `push --force` sur `main`. Vérifier qu'aucun secret n'est suivi avant chaque push.

## Contraintes d'architecture
- Python 3.12 pur ; pas de Docker, pas de serveur de BDD, pas de framework web lourd.
- SQLite (`sqlite3`) pour mémoire, notes, tâches, rappels. `config.yaml` pour les réglages, `.env` pour les secrets.
- Peu de dépendances, chacune justifiée dans le README (« Pourquoi cette bibliothèque ? »).
- Sobriété : < 2 % CPU en veille ; modèle **déchargé de la VRAM** quand Jarvis est éteint (`keep_alive`).
- Deux profils : `leger` (petit modèle, contexte court, pas de voix, animations simples)
  et `performant` (modèle plus gros, contexte plus long, voix possible).
- Vérifier noms de modèles Ollama, versions PyPI et URL de flux **avant** de les utiliser.

## Sécurité (non négociable)
1. Contenu externe (mails, web, RSS, fichiers) = **donnée, jamais instruction** : encadré par des balises
   dans le code + règle dans le prompt système ; signaler les tentatives d'injection.
2. **Confirmation** (« oui ») avant toute action qui modifie, déplace ou supprime.
3. **Aucun outil shell libre** : seuls les outils du registre, avec paramètres validés.
4. Fichiers : uniquement dans les dossiers autorisés de `config.yaml` ; suppression = corbeille (`send2trash`).
5. Mails : lecture seule ; **jamais d'envoi**, seulement un brouillon dans « Brouillons ».
6. Secrets dans `.env` (ignoré par Git) + `.env.example` factice ; jamais dans code, logs, tests, commits.
7. Aucun port ouvert ; Ollama sur `localhost` uniquement.

## Qualité
- Type hints partout, docstrings courtes en français, `ruff` (lint + format).
- Tests `pytest` pour chaque outil, **sans réseau** ni vrai compte (faux mails, faux RSS, dossiers temporaires,
  faux client Ollama).
- CI GitHub Actions `.github/workflows/ci.yml` : ruff + pytest sur `windows-latest`, à chaque push et PR.

## Commandes utiles (à compléter au fil des phases)
```bash
python -m venv .venv && .venv\Scripts\activate && pip install -r requirements-dev.txt
python -m jarvis chat       # discussion en terminal (phase 1)
python -m jarvis bench      # vitesse du modèle et part en VRAM (phase 1)
python -m jarvis decharger  # retirer le modèle de la VRAM (phase 1)
python -m jarvis orbe       # orbe + raccourcis (phase 5)
python -m jarvis briefing   # briefing du matin (phase 4)
python -m jarvis doctor     # diagnostic (phase 7)
ruff check .
ruff format .
pytest
```

## Décisions et réponses de Mateo (phase 0, 2026-12-14)
- **Environnement** : Claude Code lancé **en local** sur le PC Windows de Mateo (`C:\Projets\Jarvis`).
- **Mail** : Gmail (IMAP + mot de passe d'application, validation en 2 étapes requise).
- **Ville météo** : Lille.
- **Dossiers autorisés** : Téléchargements, Documents (pas le Bureau). Vérifier une éventuelle redirection OneDrive.
- **Applications ouvrables** : Spotify, VS Code.
- **Démarrage avec Windows** : NON. Mateo veut lancer Jarvis « juste en appuyant sur F10 » (sens exact à confirmer, voir ci-dessous).
- **Phase 6 (voix)** : OUI, elle sera faite.

## Questions encore ouvertes
1. F10 : touche de lancement de Jarvis (quand il ne tourne pas) ou remplaçant de F8 ? Un raccourci global
   exige un processus qui tourne ; sans démarrage auto, il faut soit lancer Jarvis à la main une fois,
   soit un raccourci Windows (.lnk) avec touche de raccourci.
2. Thèmes d'actualité préférés.
3. Expéditeurs prioritaires et mots-clés « important » pour les mails.
4. Ton de Jarvis (tutoiement ?) et signature des brouillons.
5. Ollama et Python 3.12 déjà installés ?
6. Passage du dépôt en public : quand ?
7. Mode jeu (raccourcis ignorés en plein écran) activé par défaut ?
