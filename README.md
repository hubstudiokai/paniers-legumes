# Les Paniers du Canal

Le site d’une petite association qui distribue des paniers de légumes. On y voit les prochaines
distributions et les bénévoles inscrits, et on peut s’inscrire pour aider.

L’association, les personnes et les dates sont inventées. Le dépôt ne contient aucune donnée
réelle&nbsp;: il sert de projet d’essai.

## Lancer le site

Il faut Python 3.13 et PostgreSQL 18. `compose.yaml` lance PostgreSQL avec Docker.

```sh
docker compose up -d
export DATABASE_URL=postgresql://app@127.0.0.1:5432/app

python -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/alembic upgrade head
.venv/bin/python -m paniers.seed
.venv/bin/gunicorn --reload
```

Le site répond sur <http://localhost:8000>, et se relance à chaque changement du code. La page
`/health` dit si le site et sa base de données fonctionnent.

| Réglage | Rôle | Par défaut |
|---|---|---|
| `DATABASE_URL` | L’adresse de la base PostgreSQL | aucun, obligatoire |
| `PORT` | Le port du site | `8000` |

## Vérifier

```sh
.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/alembic check
.venv/bin/pytest
```

Les tests utilisent la base de `DATABASE_URL`, dans un espace à part qu’ils effacent ensuite.

## Changer le site

Les règles du site (écriture, formulaires, tableaux, données) sont dans
[CONTRIBUTING.md](CONTRIBUTING.md). Lisez-les avant de changer une page&nbsp;: chaque changement
est vérifié sur ces règles avant d’être ajouté.

## Où se trouve quoi

- `paniers/` contient les pages (`pages.py`, `templates/`), les données (`models.py`), les données
  d’exemple (`seed.py`) et l’écriture des valeurs (`format.py`).
- `migrations/` contient les changements de la base de données (Alembic).
- `tests/` contient les tests.
- `requirements.in` et `requirements-dev.in` nomment les dépendances. Les fichiers `.txt` les
  figent, avec leurs empreintes. La commande qui les écrit est à leur première ligne.
