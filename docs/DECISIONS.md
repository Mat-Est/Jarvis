# Décisions techniques

Chaque choix important est noté ici avec sa raison, pour pouvoir le justifier (ou le remettre en cause).

## D1 — Ollama pour faire tourner le modèle
**Pourquoi :** installation simple sous Windows, utilise la carte graphique, gère les appels d'outils
et le déchargement de la VRAM (`keep_alive`). **Écarté :** API dans le cloud (confidentialité, coût).

## D2 — SQLite plutôt qu'un serveur de base de données
**Pourquoi :** inclus dans Python, un seul fichier, aucun service à lancer. Largement suffisant
pour des notes, tâches et rappels d'une seule personne.

## D3 — pywebview pour l'orbe
**Pourquoi :** permet de dessiner l'orbe en HTML/CSS/JS (animations fluides et faciles à modifier)
dans une fenêtre native légère, sans embarquer un navigateur complet comme Electron.

## D4 — RSS Google Actualités pour l'actu
**Pourquoi :** Google ne propose pas d'API officielle d'actualité ; les flux RSS sont publics,
gratuits, en français et sans clé. Une API (GNews, NewsAPI) reste possible en option.

## D5 — Open-Meteo pour la météo
**Pourquoi :** gratuite, sans clé d'API, précise pour la France.

## D6 — IMAP plutôt que l'API Gmail
**Pourquoi :** IMAP fait partie de la bibliothèque standard de Python (`imaplib`) et un mot de passe
d'application suffit ; l'API Gmail demanderait un projet Google Cloud et OAuth.
Limite acceptée : moins de finesse qu'avec l'API.

## D7 — Confirmation dans le code, pas seulement dans le prompt
**Pourquoi :** un modèle peut être trompé ; une vérification dans le code, non.

## D8 — Voix entièrement locale (faster-whisper + Piper)
**Pourquoi :** aucun son ne quitte le PC ; fonctionne hors ligne.

## D9 — Pas de démarrage avec Windows
**Pourquoi :** choix de Mateo (phase 0). Jarvis se lance à la demande.
