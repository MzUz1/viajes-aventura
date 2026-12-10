from persistencia.conexion import get_conexion

TABLAS = """
CREATE TABLE IF NOT EXISTS destino (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre      TEXT NOT NULL,
    pais        TEXT NOT NULL,
    descripcion TEXT,
    costo       REAL NOT NULL CHECK (costo >= 0)
);
CREATE TABLE IF NOT EXISTS paquete (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre       TEXT NOT NULL,
    fecha_inicio TEXT NOT NULL,
    fecha_fin    TEXT NOT NULL,
    cupos        INTEGER NOT NULL CHECK (cupos >= 0),
    precio       REAL NOT NULL CHECK (precio >= 0)
);
CREATE TABLE IF NOT EXISTS paquete_destino (
    paquete_id INTEGER NOT NULL REFERENCES paquete(id) ON DELETE CASCADE,
    destino_id INTEGER NOT NULL REFERENCES destino(id) ON DELETE RESTRICT,
    PRIMARY KEY (paquete_id, destino_id)
);
CREATE TABLE IF NOT EXISTS cliente (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre        TEXT NOT NULL,
    email         TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    salt          TEXT NOT NULL,
    rol           TEXT NOT NULL DEFAULT 'cliente' CHECK (rol IN ('cliente', 'admin'))
);
CREATE TABLE IF NOT EXISTS reserva (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id     INTEGER NOT NULL REFERENCES cliente(id),
    paquete_id     INTEGER NOT NULL REFERENCES paquete(id),
    fecha_reserva  TEXT NOT NULL,
    personas       INTEGER NOT NULL CHECK (personas > 0),
    total          REAL NOT NULL,
    estado         TEXT NOT NULL DEFAULT 'confirmada'
);
"""


def crear_tablas():
    with get_conexion() as conn:
        conn.executescript(TABLAS)


if __name__ == "__main__":
    crear_tablas()
    print("Base de datos lista.")
