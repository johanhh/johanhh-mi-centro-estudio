"""
escritorio.py: abre "Mi centro de estudio" como una app con su propia ventana.

Cómo funciona:
  1. Arranca el servidor Flask en un "hilo" aparte (un hilo es como un
     segundo trabajador dentro del mismo programa) en un puerto libre.
  2. pywebview abre una ventana de Windows que muestra esa página.
     Por dentro usa Edge WebView2, que ya viene con Windows 11.
  3. Cuando cierras la ventana, el programa termina y el servidor también.
"""
import sys
import threading
import traceback
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
ICONO = CARPETA / "static" / "icono.ico"

# El "nombre de app" que usa Windows para agrupar ventanas en la barra de tareas.
# Sin esto, Windows cree que la ventana es "Python" y muestra el ícono de Python.
# El acceso directo que crea crear_accesos.ps1 usa este mismo nombre, por eso
# al anclarlo a la barra, el ícono anclado y la ventana abierta son el mismo botón.
ID_APP = "Johan.MiCentroDeEstudio"


def main():
    import ctypes

    import webview
    from werkzeug.serving import make_server

    from app import crear_app

    # Tiene que ir ANTES de crear la ventana.
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(ID_APP)

    # Puerto 0 = "dame cualquier puerto libre". Así nunca choca con otro programa.
    servidor = make_server("127.0.0.1", 0, crear_app())
    puerto = servidor.server_port

    # daemon=True: el hilo del servidor se apaga solo cuando cierras la ventana.
    threading.Thread(target=servidor.serve_forever, daemon=True).start()

    webview.create_window(
        "Mi centro de estudio",
        f"http://127.0.0.1:{puerto}/",
        width=1280,
        height=860,
        min_size=(760, 560),
        background_color="#FFFDF9",  # el mismo color de fondo de la app (nada oscuro)
        # "python escritorio.py --minimizada" abre la app en segundo plano:
        # queda en la barra de tareas y la abres con un clic cuando quieras.
        # Lo usa el acceso directo de Inicio de Windows (crear_accesos.ps1).
        minimized="--minimizada" in sys.argv,
    )
    webview.start(icon=str(ICONO))  # el logo en la ventana y en la barra de tareas


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # iniciar.bat abre la app sin consola, así que si algo falla lo
        # escribimos en error.log para que puedas ver qué pasó.
        (CARPETA / "error.log").write_text(traceback.format_exc(), encoding="utf-8")
        raise
