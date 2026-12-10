from dominio.errores import ErrorNegocio
from dominio.reserva import Reserva
from persistencia.conexion import get_conexion

_SELECT = ("SELECT r.*, p.nombre AS paquete_nombre, c.nombre AS cliente_nombre "
           "FROM reserva r JOIN paquete p ON p.id = r.paquete_id "
           "JOIN cliente c ON c.id = r.cliente_id ")


def _a_reserva(f):
    return Reserva(id=f["id"], cliente_id=f["cliente_id"], paquete_id=f["paquete_id"],
                   fecha_reserva=f["fecha_reserva"], personas=f["personas"], total=f["total"],
                   estado=f["estado"], paquete_nombre=f["paquete_nombre"],
                   cliente_nombre=f["cliente_nombre"])


def crear_descontando_cupos(r: Reserva) -> int:
    """Inserta la reserva y descuenta cupos en una sola transacción."""
    with get_conexion() as conn:
        cur = conn.execute(
            "UPDATE paquete SET cupos = cupos - ? WHERE id = ? AND cupos >= ?",
            (r.personas, r.paquete_id, r.personas))
        if cur.rowcount == 0:
            raise ErrorNegocio("No hay cupos suficientes para esa cantidad de personas.")
        cur = conn.execute(
            "INSERT INTO reserva (cliente_id, paquete_id, fecha_reserva, personas, total, estado) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (r.cliente_id, r.paquete_id, r.fecha_reserva, r.personas, r.total, r.estado))
        return cur.lastrowid


def listar_por_cliente(cliente_id) -> list[Reserva]:
    with get_conexion() as conn:
        filas = conn.execute(_SELECT + "WHERE r.cliente_id = ? ORDER BY r.id DESC", (cliente_id,))
        return [_a_reserva(f) for f in filas]


def listar_todas() -> list[Reserva]:
    with get_conexion() as conn:
        return [_a_reserva(f) for f in conn.execute(_SELECT + "ORDER BY r.id DESC")]


def obtener(reserva_id) -> Reserva | None:
    with get_conexion() as conn:
        f = conn.execute(_SELECT + "WHERE r.id = ?", (reserva_id,)).fetchone()
        return _a_reserva(f) if f else None


def cancelar_devolviendo_cupos(reserva: Reserva):
    with get_conexion() as conn:
        conn.execute("UPDATE reserva SET estado = 'cancelada' WHERE id = ?", (reserva.id,))
        conn.execute("UPDATE paquete SET cupos = cupos + ? WHERE id = ?",
                     (reserva.personas, reserva.paquete_id))
