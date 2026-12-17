# Journal de bord — Jarvis

| Date | Phase | Fait | Reste |
|---|---|---|---|
| 2026-12-11 | 0 — cadrage | Lecture de PROMPT.md, résumé, questions posées à Mateo, création de `CLAUDE.md` et `docs/JOURNAL.md`. Dépôt GitHub `Mat-Est/Jarvis` introuvable ou inaccessible depuis la session cloud. | Réponses de Mateo, choix de l'environnement de travail, création du dépôt, puis phase 1. |
| 2026-12-14 | 0 — cadrage | Réponses de Mateo notées dans `CLAUDE.md` (local, Gmail, Lille, Téléchargements + Documents, Spotify + VS Code, pas de démarrage auto, F10, voix oui). Le projet passe en local. | Copier `CLAUDE.md` et `docs/JOURNAL.md` dans `C:\Projets\Jarvis`, répondre aux questions ouvertes, créer le dépôt, puis phase 1. |
| 2026-12-16 | 0 — cadrage | Dépôt GitHub `Mat-Est/jarvis` accessible ; premier commit (PROMPT.md, CLAUDE.md, journal) poussé sur `main`. | Récupérer le dépôt en local (`git clone`), répondre aux questions ouvertes, puis phase 1. |
| 2026-12-16 | 0 — cadrage | Branche `phase-0-docs` : .gitignore, README, documentation de conception (cas d'usage, architecture + schémas Mermaid, états de l'orbe, outils, sécurité, personnalisation, dépannage, feuille de route, décisions, glossaire, conventions). | Merger la branche dans `main`, trancher F10 et les questions ouvertes, puis phase 1. |
| 2026-12-17 | 1 — socle | Session cloud : pyproject, dépendances, config + profils (hôte Ollama local obligatoire), client Ollama en streaming, prompt système anti-injection, `chat`, `bench`, `decharger`, CI Windows, comparatif des modèles. Bug corrigé : plantage quand Ollama est éteint. 36 tests. | Sur le PC : installer Ollama, `ollama pull qwen3:8b` et `qwen3:4b`, `python -m jarvis bench`, noter les mesures, tester `chat`. Puis PR et tag `v0.1.0`. |
