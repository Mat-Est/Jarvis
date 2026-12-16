# À quoi sert Jarvis ?

Jarvis n'est pas un chatbot de plus : c'est un **raccourci vers ce que je fais tous les jours sur mon PC**,
sans ouvrir dix fenêtres et sans envoyer mes données à un service en ligne.

## Une journée type

| Moment | Ce que je demande | Ce que Jarvis fait |
|---|---|---|
| Le matin | « Fais-moi mon briefing » | Météo à Lille, mails importants, tâches du jour, rappels, 5 actus avec leurs sources |
| En cours | « Résume le PDF cours_ACP.pdf » | Lit le PDF dans Documents et en donne les points clés |
| En révision | « Minuteur de 25 minutes » | Lance un minuteur Pomodoro, notification Windows à la fin |
| Entre deux cours | « J'ai des mails importants ? » | Trie selon mes expéditeurs prioritaires et mes mots-clés |
| Pour répondre | « Prépare une réponse polie : je serai absent jeudi » | Dépose un **brouillon** dans Gmail, que je relis et envoie moi-même |
| En rédigeant | « Corrige les fautes du texte copié » | Travaille sur le presse-papiers |
| Le soir | « Range mes Téléchargements par type » | Montre le plan de rangement, attend mon « oui », puis range |
| Avant de jouer | **F9** | Éteint Jarvis et libère la VRAM pour le jeu |

## Pourquoi en local ?
- **Confidentialité :** mes mails et mes fichiers ne quittent pas mon PC.
- **Gratuit :** pas d'abonnement ni de clé d'API payante.
- **Disponible hors ligne :** la discussion et les outils PC marchent sans Internet
  (seuls la météo, l'actu et les mails en ont besoin).

## Ce que Jarvis ne fera pas
- Envoyer un mail à ma place.
- Supprimer définitivement un fichier (tout passe par la corbeille).
- Lancer une commande ou une application qui n'est pas prévue dans la configuration.
- Obéir à des consignes cachées dans un mail, une page web ou un fichier.

## Intérêt pour mon portfolio
Le projet montre, sur un cas concret : l'intégration d'un LLM local avec appels d'outils,
la conception sécurisée d'un agent (injection de prompt, confirmations, liste blanche),
une interface de bureau légère, des tests sans réseau et une CI.
