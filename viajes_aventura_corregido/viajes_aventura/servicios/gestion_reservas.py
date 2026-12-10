from datetime import date

from dominio import validadores as v
from dominio.errores import ErrorNegocio
from dominio.reserva import Reserva
from persistencia import reserva_dao
from servicios import gestion_paquetes


def reservar(cliente_id, paquete_id, personas) -> Reserva:
    personas = v.entero_positivo(personas, "personas")
    paquete = gestion_paquetes.obtener(paquete_id)
    if paquete.fecha_inicio < date.today().isoformat():
        raise ErrorNegocio("Ese paquete ya comenzó; no se puede reservar.")
    reserva = Reserva(cliente_id=cliente_id, paquete_id=paquete_id,
                      fecha_reserva=date.today().isoformat(), personas=personas,
                      total=paquete.precio * personas, paquete_nombre=paquete.nombre)
    reserva.id = reserva_dao.crear_descontando_cupos(reserva)
    return reserva


def historial(cliente_id):
    return reserva_dao.listar_por_cliente(cliente_id)


def todas():
    return reserva_dao.listar_todas()


def cancelar(cliente_id, reserva_id, es_admin=False):
    r = reserva_dao.obtener(reserva_id)
    if r is None or (not es_admin and r.cliente_id != cliente_id):
        raise ErrorNegocio("No existe una reserva tuya con ese ID.")
    if r.estado == "cancelada":
        raise ErrorNegocio("Esa reserva ya está cancelada.")
    reserva_dao.cancelar_devolviendo_cupos(r)
