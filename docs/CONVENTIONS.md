# Conventions de développement

## Commits
Format [Conventional Commits](https://www.conventionalcommits.org/fr/), en français :

```text
type(portée): description courte au présent
```

| Type | Usage |
|---|---|
| `feat` | nouvelle fonctionnalité |
| `fix` | correction de bug |
| `test` | ajout ou modification de tests |
| `docs` | documentation |
| `refactor` | réorganisation du code sans changer le comportement |
| `chore` | maintenance (dépendances, configuration) |
| `ci` | intégration continue |
| `perf` | performance |
| `style` | mise en forme uniquement |

Portées courantes : `agent`, `llm`, `outils`, `mails`, `news`, `meteo`, `orbe`, `voix`, `config`.

**Un commit = un changement logique.** Pas de commit fourre-tout.

## Branches et versions
- Une branche par phase : `phase-1-socle`, `phase-2-outils-pc`…
- Fin de phase : pull request → merge **avec commit de merge** (pas de squash) → tag `vX.Y.0`.
- Jamais de `push --force` sur `main`.

## Code
- Python 3.12, type hints partout, docstrings courtes en français.
- `ruff check .` et `ruff format .` avant chaque commit.
- Chaque outil a ses tests `pytest`, sans réseau.
