from dominio.destino import Destino
from dominio.paquete import Paquete
from persistencia.conexion import get_conexion


def _destinos_de(conn, paquete_id):
    filas = conn.execute(
        "SELECT d.* FROM destino d JOIN paquete_destino pd ON pd.destino_id = d.id "
        "WHERE pd.paquete_id = ? ORDER BY d.nombre", (paquete_id,))
    return [Destino(id=f["id"], nombre=f["nombre"], pais=f["pais"],
                    descripcion=f["descripcion"] or "", costo=f["costo"]) for f in filas]


def _a_paquete(conn, f):
    return Paquete(id=f["id"], nombre=f["nombre"], fecha_inicio=f["fecha_inicio"],
                   fecha_fin=f["fecha_fin"], cupos=f["cupos"], precio=f["precio"],
                   destinos=_destinos_de(conn, f["id"]))


def crear(p: Paquete) -> int:
    with get_conexion() as conn:
        cur = conn.execute(
            "INSERT INTO paquete (nombre, fecha_inicio, fecha_fin, cupos, precio) "
            "VALUES (?, ?, ?, ?, ?)",
            (p.nombre, p.fecha_inicio, p.fecha_fin, p.cupos, p.precio))
        conn.executemany("INSERT INTO paquete_destino (paquete_id, destino_id) VALUES (?, ?)",
                         [(cur.lastrowid, d.id) for d in p.destinos])
        return cur.lastrowid


def listar(solo_disponibles=False) -> list[Paquete]:
    sql = "SELECT * FROM paquete"
    if solo_disponibles:
        sql += " WHERE cupos > 0"
    with get_conexion() as conn:
        return [_a_paquete(conn, f) for f in conn.execute(sql + " ORDER BY fecha_inicio")]


def obtener(paquete_id: int) -> Paquete | None:
    with get_conexion() as conn:
        f = conn.execute("SELECT * FROM paquete WHERE id = ?", (paquete_id,)).fetchone()
        return _a_paquete(conn, f) if f else None


def actualizar(p: Paquete) -> bool:
    with get_conexion() as conn:
        cur = conn.execute(
            "UPDATE paquete SET nombre=?, fecha_inicio=?, fecha_fin=?, cupos=?, precio=? WHERE id=?",
            (p.nombre, p.fecha_inicio, p.fecha_fin, p.cupos, p.precio, p.id))
        conn.execute("DELETE FROM paquete_destino WHERE paquete_id = ?", (p.id,))
        conn.executemany("INSERT INTO paquete_destino (paquete_id, destino_id) VALUES (?, ?)",
                         [(p.id, d.id) for d in p.destinos])
        return cur.rowcount > 0


def eliminar(paquete_id: int) -> bool:
    with get_conexion() as conn:
        cur = conn.execute("DELETE FROM paquete WHERE id = ?", (paquete_id,))
        return cur.rowcount > 0


def tiene_reservas(paquete_id: int) -> bool:
    with get_conexion() as conn:
        return conn.execute("SELECT 1 FROM reserva WHERE paquete_id = ? LIMIT 1",
                            (paquete_id,)).fetchone() is not None
