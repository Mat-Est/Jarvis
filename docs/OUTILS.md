# Catalogue des outils

Le modèle ne peut appeler **que** les outils de ce catalogue. Chaque outil a un niveau de risque :

- **lecture** : exécuté directement ;
- **modification** : Jarvis montre exactement ce qu'il va faire et attend un « oui ».

| Outil | Fichier | Exemples de demandes | Risque | Phase |
|---|---|---|---|---|
| Système | `tools/system.py` | « Combien de RAM j'utilise ? », « Qui consomme le plus de CPU ? » | lecture | 2 |
| Applications | `tools/apps.py` | « Ouvre Spotify », « Lance VS Code », « Ouvre YouTube » | lecture* | 2 |
| Fichiers : chercher, lire, résumer | `tools/files.py` | « Trouve mes PDF de cette semaine », « Résume cours_ACP.pdf » | lecture | 2 |
| Fichiers : ranger, corbeille | `tools/files.py` | « Range mes Téléchargements par type » | **modification** | 2 |
| Notes et tâches | `tools/notes.py` | « Note que je dois rendre le rapport RSE vendredi » | modification légère** | 2 |
| Rappels et minuteurs | `tools/reminders.py` | « Rappelle-moi dans 20 min de sortir le linge » | modification légère** | 2 |
| Presse-papiers | `tools/clipboard.py` | « Traduis le presse-papiers en anglais » | lecture | 2 |
| Météo | `tools/weather.py` | « Faut-il un parapluie aujourd'hui ? » | lecture | 2 |
| Mails : lire, résumer | `tools/mails.py` | « Récap de mes mails du jour » | lecture | 3 |
| Mails : brouillon | `tools/mails.py` | « Prépare une réponse polie… » | **modification** | 3 |
| Actualité | `tools/news.py` | « Les dernières news sur l'IA » | lecture | 4 |
| Mémoire longue | `core/memory.py` | « Retiens que… », « Oublie ça » | modification légère** | 7 |

\* Seules les applications listées dans `config.yaml` peuvent être ouvertes (liste blanche).
\*\* Ces actions ne touchent que la base SQLite de Jarvis : à décider en phase 2 si elles demandent
une confirmation (proposition : non, mais Jarvis annonce ce qu'il a enregistré).

## Ajouter un outil (procédure prévue)
1. Créer `jarvis/tools/mon_outil.py` avec une fonction typée et une docstring en français.
2. L'enregistrer dans le registre avec son schéma de paramètres et son niveau de risque.
3. Écrire les tests dans `tests/test_mon_outil.py`, sans réseau.
4. Ajouter une ligne dans ce tableau.
