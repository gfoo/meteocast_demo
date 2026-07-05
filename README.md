# meteocast_demo

Petit projet démo qui utilise la librairie [`meteocast`](https://github.com/gfoo/meteocast)
pour afficher la météo courante ou les prévisions d'une ville. Géré avec [uv](https://docs.astral.sh/uv/).

## Installation

```bash
uv sync
```

Par défaut, `meteocast` est résolu depuis **PyPI**.

## Utilisation

La ville peut être passée en argument ; sinon elle est demandée à l'exécution.

```bash
# Météo courante
uv run meteocast-demo current Lausanne

# Prévisions (5 jours par défaut)
uv run meteocast-demo forecast Lausanne
uv run meteocast-demo forecast Lausanne --days 3

# Sans argument : la ville est demandée
uv run meteocast-demo current
```

## Dépendance via Artifactory (JFrog)

Un index Artifactory est déjà déclaré dans `pyproject.toml`, interrogé **en
premier**, avec **fallback automatique sur PyPI** : si un paquet existe sur
l'Artifactory il en est tiré, sinon uv retombe sur PyPI (stratégie par défaut
`first-index`). Il ne reste qu'à renseigner la configuration :

1. Compléter l'URL de l'index dans `pyproject.toml` :

   ```toml
   [[tool.uv.index]]
   name = "artifactory"
   url = "https://artifactory.example.com/artifactory/api/pypi/REPO/simple/"
   ```

2. Fournir les identifiants via les variables d'environnement :

   ```bash
   export UV_INDEX_ARTIFACTORY_USERNAME="<user>"
   export UV_INDEX_ARTIFACTORY_PASSWORD="<token>"
   ```

3. Régénérer le lockfile une fois l'URL réelle en place :

   ```bash
   uv lock && uv sync
   ```

> Le fallback joue sur l'**absence du nom** du paquet, pas sur une version
> précise. Pour autoriser uv à comparer les versions entre tous les index,
> ajouter `index-strategy = "unsafe-best-match"` sous `[tool.uv]` (attention :
> cela affaiblit la protection contre le *dependency confusion*).
