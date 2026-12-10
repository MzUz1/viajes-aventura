"""Qué puede hacer cada rol. Las pantallas consultan aquí antes de ejecutar una acción."""
from dominio.errores import ErrorNegocio

PERMISOS = {
    "admin": {"gestionar_destinos", "gestionar_paquetes", "ver_todas_reservas",
              "cancelar_reservas"},
    "cliente": {"ver_paquetes", "reservar", "ver_historial", "cancelar_reservas"},
}


def tiene_permiso(cliente, permiso: str) -> bool:
    return permiso in PERMISOS.get(cliente.rol, set())


def exigir(cliente, permiso: str):
    if not tiene_permiso(cliente, permiso):
        raise ErrorNegocio("No tienes permisos para realizar esta acción.")
