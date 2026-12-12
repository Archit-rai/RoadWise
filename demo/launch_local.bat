@echo off
setlocal
set "REPO_ROOT=%~dp0.."
pushd "%REPO_ROOT%"

if not exist ".venv" (
  echo Creating a local Python 3.11 virtual environment...
  py -3.11 -m venv .venv
)
call ".venv\Scripts\activate.bat"

python -m pip install --upgrade pip
python -m pip install -r "demo\requirements.txt"

if not exist "models\damage_best.pt" (
  echo WARNING: Add the private damage checkpoint at models\damage_best.pt
)
if not exist "models\sign_best.pt" (
  echo WARNING: Add the private traffic-sign checkpoint at models\sign_best.pt
)

set ROADWISE_SHARE=0
python "demo\app.py"
pause
popd
