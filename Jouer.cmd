@echo off
cd /d "%~dp0"
set "PY=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
if not exist "%PY%" set "PY=python"
if not exist "Captures" mkdir Captures
if not exist "assets\plain.png" (
  "%PY%" prepare.py
  if errorlevel 1 goto failed
)
"%PY%" game.py %*
if errorlevel 1 goto failed
exit /b 0
:failed
echo Voir README.md pour les dependances.
pause
exit /b 1
