param(
  [string]$PythonExe = "python"
)
Set-Location -Path "..\backend"
$venvPath = ".\.venv"
& $PythonExe -m venv $venvPath
. "$venvPath\Scripts\Activate.ps1"
python -m pip install -U pip
python -m pip install -r requirements.txt
Write-Host "Backend environment ready."
