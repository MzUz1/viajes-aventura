import sqlite3

from dominio.errores import ErrorNegocio
from persistencia.conexion import get_conexion


def crear(nombre, email, password_hash, salt, rol="cliente") -> int:
    try:
        with get_conexion() as conn:
            cur = conn.execute(
                "INSERT INTO cliente (nombre, email, password_hash, salt, rol) "
                "VALUES (?, ?, ?, ?, ?)", (nombre, email, password_hash, salt, rol))
            return cur.lastrowid
    except sqlite3.IntegrityError:
        raise ErrorNegocio("Ya existe un usuario registrado con ese email.")


def buscar_por_email(email):
    """Devuelve la fila completa (incluye hash y salt) o None."""
    with get_conexion() as conn:
        return conn.execute("SELECT * FROM cliente WHERE email = ?", (email,)).fetchone()
