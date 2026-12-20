@echo off
REM ================================================================
REM  iniciar.bat: abre "Mi centro de estudio" con doble clic.
REM ================================================================

REM %~dp0 es la carpeta donde está este .bat. Así funciona aunque
REM lo abras desde un acceso directo en el escritorio.
cd /d "%~dp0"

if not exist ".venv\Scripts\activate.bat" (
    echo No encuentro el entorno virtual .venv
    echo Primero sigue los pasos de instalacion del README.md:
    echo     python -m venv .venv
    echo     .venv\Scripts\activate
    echo     pip install -r requirements.txt
    pause
    exit /b 1
)

REM Activa el entorno virtual (usa las librerías de .venv y no las de todo el PC).
call ".venv\Scripts\activate.bat"

REM pythonw = Python sin ventana negra de consola. "start" lo lanza y este .bat se cierra.
REM Si la app no abre, mira el archivo error.log o corre: python escritorio.py
start "" pythonw escritorio.py
