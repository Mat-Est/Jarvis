# Choisir le modèle (RTX 3070, 8 Go de VRAM)

Sources : pages du catalogue Ollama consultées le 17/12/2026
([qwen3](https://ollama.com/library/qwen3/tags), [qwen3.5](https://ollama.com/library/qwen3.5),
[llama3.1](https://ollama.com/library/llama3.1), [mistral-nemo](https://ollama.com/library/mistral-nemo)).
Les tailles sont celles du téléchargement. En VRAM, il faut ajouter le contexte de la conversation
(environ 0,5 à 1,5 Go selon la longueur), d'où une marge nécessaire sur 8 Go.
**Les vitesses sont à mesurer sur le PC** avec `python -m jarvis bench`.

| Modèle | Téléchargement | Outils | Réflexion | Tient dans 8 Go ? | Pour quoi |
|---|---|---|---|---|---|
| `qwen3:8b` | 5,2 Go | ✅ | ✅ (désactivable) | ✅ avec de la marge | **profil `performant`** (choix par défaut) |
| `qwen3:4b` | 2,5 Go | ✅ | ✅ | ✅ largement | **profil `leger`** |
| `qwen3.5:9b` (q4_K_M) | 6,6 Go | ✅ | ✅ | ⚠️ juste, contexte réduit | plus récent, à tester |
| `qwen3.5:4b` | 4,0 Go (3,3 Go en q4_K_M) | ✅ | ✅ | ✅ | alternative au profil `leger` |
| `llama3.1:8b` | 4,9 Go | ✅ | ❌ | ✅ | solide, mais moins bon en français que Qwen d'après sa réputation (à vérifier) |
| `mistral-nemo` (12B) | 7,1 Go | ✅ | ❌ | ❌ déborde avec le contexte | déconseillé |
| `qwen3:14b` | > 8 Go | ✅ | ✅ | ❌ déborde | déconseillé (lent) |

## Procédure sur le PC
```bash
ollama pull qwen3:8b
```
```bash
ollama pull qwen3:4b
```
```bash
python -m jarvis bench
```
```bash
python -m jarvis --profil leger bench
```

`bench` affiche la vitesse en tokens/s et la **part du modèle en VRAM** : si elle est inférieure
à 100 %, une partie tourne sur le CPU et Jarvis sera lent.

## Mesures sur la RTX 3070
| Modèle | Tokens/s | Part en VRAM | Chargement | Date |
|---|---|---|---|---|
| _à remplir après `bench`_ | | | | |
