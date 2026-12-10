"""Crea el usuario administrador inicial. Se puede ejecutar solo: python crear_admin.py
Las credenciales salen del archivo .env (ver .env.example)."""
from dominio.errores import ErrorNegocio
from persistencia.conexion import leer_env
from persistencia.crear_db import crear_tablas
from servicios import autenticacion


def crear_admin() -> bool:
    """Devuelve True si lo creó y False si ya existía."""
    crear_tablas()
    try:
        autenticacion.registrar(leer_env("ADMIN_NOMBRE", "Administrador"),
                                leer_env("ADMIN_EMAIL", "admin@viajesaventura.cl"),
                                leer_env("ADMIN_PASSWORD", "Admin123!"), rol="admin")
        return True
    except ErrorNegocio:
        return False


if __name__ == "__main__":
    if crear_admin():
        print("Administrador creado.")
    else:
        print("El administrador ya existía.")
