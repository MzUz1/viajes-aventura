import sqlite3

from dominio.destino import Destino
from dominio.errores import ErrorNegocio
from persistencia.conexion import get_conexion


def _a_destino(fila):
    return Destino(id=fila["id"], nombre=fila["nombre"], pais=fila["pais"],
                   descripcion=fila["descripcion"] or "", costo=fila["costo"])


def crear(d: Destino) -> int:
    with get_conexion() as conn:
        cur = conn.execute(
            "INSERT INTO destino (nombre, pais, descripcion, costo) VALUES (?, ?, ?, ?)",
            (d.nombre, d.pais, d.descripcion, d.costo))
        return cur.lastrowid


def listar() -> list[Destino]:
    with get_conexion() as conn:
        return [_a_destino(f) for f in conn.execute("SELECT * FROM destino ORDER BY nombre")]


def obtener(destino_id: int) -> Destino | None:
    with get_conexion() as conn:
        fila = conn.execute("SELECT * FROM destino WHERE id = ?", (destino_id,)).fetchone()
        return _a_destino(fila) if fila else None


def actualizar(d: Destino) -> bool:
    with get_conexion() as conn:
        cur = conn.execute(
            "UPDATE destino SET nombre=?, pais=?, descripcion=?, costo=? WHERE id=?",
            (d.nombre, d.pais, d.descripcion, d.costo, d.id))
        return cur.rowcount > 0


def eliminar(destino_id: int) -> bool:
    try:
        with get_conexion() as conn:
            cur = conn.execute("DELETE FROM destino WHERE id = ?", (destino_id,))
            return cur.rowcount > 0
    except sqlite3.IntegrityError:
        raise ErrorNegocio("No se puede eliminar: el destino forma parte de algún paquete.")
