# =====================================================================
#  crear_inicio.ps1: hace que "Mi centro de estudio" se abra sola,
#  minimizada (en segundo plano), cada vez que prendes el computador.
#
#  Cómo usarlo (una sola vez), desde la carpeta del proyecto:
#      powershell -ExecutionPolicy Bypass -File .\crear_inicio.ps1
#
#  Para quitarlo: Win + R -> shell:startup -> borra "Mi centro de estudio".
# =====================================================================

$proyecto = $PSScriptRoot
$pythonw  = Join-Path $proyecto ".venv\Scripts\pythonw.exe"

if (-not (Test-Path $pythonw)) {
    Write-Host "No encuentro el entorno virtual .venv. Sigue primero los pasos del README."
    exit 1
}

# La carpeta "Inicio" de Windows: lo que pongas aquí se abre al prender el PC.
$inicio = [Environment]::GetFolderPath("Startup")
$ruta   = Join-Path $inicio "Mi centro de estudio.lnk"

# Creamos el acceso directo. Apunta a pythonw (Python sin ventana negra)
# y le pasa --minimizada para que la app arranque en segundo plano.
$shell = New-Object -ComObject WScript.Shell
$atajo = $shell.CreateShortcut($ruta)
$atajo.TargetPath       = $pythonw
$atajo.Arguments        = "escritorio.py --minimizada"
$atajo.WorkingDirectory = $proyecto
$atajo.IconLocation     = Join-Path $proyecto "static\icono.ico"
$atajo.Description      = "Mi centro de estudio"
$atajo.Save()

Write-Host "Listo. Acceso directo creado en: $ruta"
