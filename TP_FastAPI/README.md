# Lab: a FastAPI project in folders (not graded)

Open **TP_FastAPI.ipynb**: it explains the goal, the plan and the five questions.
If you are stuck, open **TP_FastAPI_Hints.ipynb** (one hint at a time).

Open a terminal in this folder (you must see `app`, `check.py`, `requirements.txt`).

Windows, PowerShell (your prompt starts with `PS`):

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt

If activation is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.

Windows, Git Bash (your prompt contains `MINGW64`):

    python -m venv .venv
    source .venv/Scripts/activate
    pip install -r requirements.txt

macOS or Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Check your work with `python check.py`. Run the API with `python -m uvicorn app.main:app --reload`.
