"""
db.py: todo lo que tiene que ver con abrir la base de datos SQLite.

Usamos el módulo sqlite3, que ya viene con Python (no hay que instalar nada).
SQLite guarda TODA la base de datos en un solo archivo: estudio.db.
"""
import sqlite3
from pathlib import Path

# Carpeta donde está este archivo (la carpeta del proyecto).
CARPETA = Path(__file__).resolve().parent
RUTA_DB_PREDETERMINADA = CARPETA / "estudio.db"
RUTA_SCHEMA = CARPETA / "schema.sql"


def conectar(ruta_db):
    """Abre una conexión a la base de datos y la devuelve."""
    con = sqlite3.connect(ruta_db)
    # row_factory = sqlite3.Row hace que cada fila se pueda leer por nombre
    # de columna, como un diccionario: fila["texto"] en vez de fila[2].
    con.row_factory = sqlite3.Row
    return con


def inicializar(ruta_db):
    """
    Crea las tablas si no existen. Se llama cada vez que arranca la app.
    Como schema.sql usa "CREATE TABLE IF NOT EXISTS", no borra tus datos:
    la primera vez crea estudio.db y las demás veces no hace nada.
    """
    con = conectar(ruta_db)
    try:
        # executescript ejecuta varias sentencias SQL seguidas (todo el archivo).
        con.executescript(RUTA_SCHEMA.read_text(encoding="utf-8"))
        con.commit()
    finally:
        con.close()
