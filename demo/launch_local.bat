@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv" (
  echo Creating a local virtual environment...
  py -3.11 -m venv .venv
)
call .venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if not exist "models\damage_best.pt" echo WARNING: Place damage best.pt at models\damage_best.pt
if not exist "models\sign_best.pt" echo WARNING: Place traffic-sign best.pt at models\sign_best.pt
set ROADWISE_SHARE=0
python app.py
pause
