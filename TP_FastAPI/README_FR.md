# TP : un projet FastAPI en dossiers (non noté)

Ouvrez **TP_FastAPI_FR.ipynb** : il explique l'objectif, le plan et les cinq questions.
Si vous êtes bloqué, ouvrez **TP_FastAPI_Hints_FR.ipynb** (un indice à la fois).

Ouvrez un terminal dans ce dossier (vous devez voir `app`, `check.py`, `requirements.txt`).

Windows, PowerShell (votre prompt commence par `PS`) :

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt

Si l'activation est bloquée, lancez `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` puis activez à nouveau.

Windows, Git Bash (votre prompt contient `MINGW64`) :

    python -m venv .venv
    source .venv/Scripts/activate
    pip install -r requirements.txt

macOS ou Linux :

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Vérifiez votre travail avec `python check.py`. Lancez l'API avec `python -m uvicorn app.main:app --reload`.
