# FIFA 2026 AI Agent

A local Python/Streamlit starter repository for collecting tournament data, analysing standings, generating explainable AI commentary with Ollama, exporting PDF reports, and optionally sending reports through Gmail.

## Important notes
- The 2026 tournament has concluded by the date this project is being prepared (December 2026). The FIFA standings URL may no longer expose a live competition table. The collector therefore treats the FIFA page as a best-effort source and supports importing CSV/JSON snapshots.
- Predictions and probabilities are estimates, not guarantees. Do not label an LLM-generated number as a statistically calibrated probability.
- **Never commit OAuth client secrets, access tokens, passwords, or `.env` files.** The uploaded project brief contained a Google OAuth client secret. Revoke/rotate that secret in Google Cloud Console before using Gmail automation. Create a new OAuth client and keep its JSON file local; this repo ignores it.

## Requirements
- Windows 10/11
- Python 3.12
- Ollama installed locally (optional for AI commentary)
- VS Code

## Setup (PowerShell)
```powershell
cd D:\TEMP\fifa-2026-ai-agent
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
streamlit run app.py
```

Pull a local model if using Ollama:
```powershell
ollama pull phi3
```
Set `OLLAMA_MODEL=phi3` in `.env`.

## Data input
Use the dashboard's CSV/JSON upload to load a snapshot. Recommended CSV columns:
`group, team, played, won, drawn, lost, goals_for, goals_against, points`

The app derives goal difference when it is absent. FIFA page scraping is intentionally conservative because page markup and access rules can change.

## Gmail
Gmail sending is disabled until OAuth is configured. Use Google OAuth Desktop app credentials saved locally as `credentials.json`; follow Google's current OAuth consent and testing requirements. Do not use a client secret pasted into source code. First test with your own address.

## Daily scheduling
The `src/scheduler.py` script is a simple daily runner. For reliable Windows operation, use Windows Task Scheduler to run:
```powershell
python -m src.scheduler
```
Configure the task to start in the project directory and use the virtual environment's Python executable.

## GitHub
Create a new public or private repository named `fifa-2026-ai-agent`, then upload the contents of this folder using GitHub's web interface. Do not upload `.env`, `credentials.json`, token files, local databases, generated reports, or private data.
