import os
import sqlite3

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _cargar_env():
    """Lee el archivo .env de la raíz (si existe) sin depender de librerías externas."""
    ruta = os.path.join(RAIZ, ".env")
    if not os.path.exists(ruta):
        return
    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                clave, valor = linea.split("=", 1)
                os.environ.setdefault(clave.strip(), valor.strip().strip('"').strip("'"))


_cargar_env()


def leer_env(clave, defecto=None):
    return os.environ.get(clave, defecto)


def ruta_db():
    ruta = leer_env("DB_PATH", "viajes_aventura.db")
    return ruta if os.path.isabs(ruta) else os.path.join(RAIZ, ruta)


def get_conexion():
    conn = sqlite3.connect(ruta_db())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
