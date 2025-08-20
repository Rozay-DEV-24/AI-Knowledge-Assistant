Set-Location -Path "..\backend"
. ".\.venv\Scripts\Activate.ps1"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
