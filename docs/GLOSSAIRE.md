# Glossaire

| Terme | Définition simple |
|---|---|
| **LLM** | Grand modèle de langage : le « cerveau » qui comprend et rédige du texte. |
| **Ollama** | Logiciel qui télécharge et fait tourner des LLM sur son propre PC. |
| **VRAM** | Mémoire de la carte graphique (8 Go sur la RTX 3070). Le modèle doit y tenir pour être rapide. |
| **keep_alive** | Réglage d'Ollama : combien de temps le modèle reste en VRAM après une requête. `0` = déchargé tout de suite. |
| **Tokens/seconde** | Vitesse d'écriture du modèle (un token ≈ un morceau de mot). |
| **Appel d'outil** | Le modèle ne fait pas l'action lui-même : il demande au programme d'appeler une fonction précise avec des paramètres. |
| **Agent** | Programme qui enchaîne : question → appels d'outils → réponse. |
| **Injection de prompt** | Texte caché dans un contenu (mail, page web) qui essaie de donner des ordres au modèle. |
| **Streaming** | Affichage de la réponse au fur et à mesure qu'elle est écrite. |
| **IMAP** | Protocole standard pour lire ses mails depuis un programme. |
| **Mot de passe d'application** | Mot de passe spécial, créé dans le compte Google, réservé à un programme. |
| **RSS** | Format de flux qui liste les derniers articles d'un site. |
| **Machine à états** | Modèle où le programme est toujours dans un seul état (Éteint, Veille, Actif) avec des règles de passage. |
| **CI** | Intégration continue : GitHub lance automatiquement lint et tests à chaque push. |
| **Conventional Commits** | Format de message de commit : `type(portée): description`. |
