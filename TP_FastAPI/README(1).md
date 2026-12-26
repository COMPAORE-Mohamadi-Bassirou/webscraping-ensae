# TP FastAPI : mini API de bibliothèque

**Auteur :** Mohamadi Bassirou COMPAORE (ENSAE Dakar)

Petite API qui gère une liste de livres. Le but du TP est d'apprendre à découper un projet FastAPI en dossiers, chacun avec un seul rôle.

## Organisation

| Fichier | Rôle |
|---|---|
| `app/schemas/book.py` | forme des données (`BookIn`, `Book`) |
| `app/utils/text.py` | nettoyage des espaces dans un texte |
| `app/services/book_service.py` | la logique : lister, chercher, ajouter, supprimer |
| `app/routers/books.py` | les endpoints et les codes de statut |
| `app/main.py` | création de l'application et branchement du router |

## Installation

```bash
python -m venv .venv
source .venv/Scripts/activate   # Git Bash
# .venv\Scripts\Activate.ps1    (PowerShell)
# source .venv/bin/activate     (macOS, Linux)
pip install -r requirements.txt
```

## Vérification et lancement

```bash
python check.py
python -m uvicorn app.main:app --reload
```

La documentation interactive est sur http://127.0.0.1:8000/docs

## Endpoints

| Méthode | Adresse | Résultat |
|---|---|---|
| GET | `/books` | liste des livres (filtre possible avec `?author=`) |
| GET | `/books/{book_id}` | un livre, sinon 404 |
| POST | `/books` | ajoute un livre (201), 409 si le titre existe déjà |
| DELETE | `/books/{book_id}` | supprime le livre (204), sinon 404 |

Les données sont gardées en mémoire : elles reviennent à zéro quand on redémarre le serveur.

## Questions de réflexion

1. **Passer à une base de données :** c'est surtout `book_service.py` qui change.
2. **Pourquoi pas de `HTTPException` dans le service :** il ne doit pas dépendre du web. C'est le router qui choisit le code de statut.
3. **Qui répond 422 :** FastAPI, grâce au schéma Pydantic.
