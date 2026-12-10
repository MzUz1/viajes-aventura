from dominio import validadores as v
from dominio.errores import ErrorNegocio
from dominio.paquete import Paquete
from persistencia import paquete_dao
from servicios import gestion_destinos


def _construir(nombre, inicio, fin, cupos, precio, ids_destinos, id=None) -> Paquete:
    inicio = v.fecha_valida(inicio, "fecha de inicio")
    fin = v.fecha_valida(fin, "fecha de fin")
    if fin < inicio:
        raise ErrorNegocio("La fecha de fin no puede ser anterior a la de inicio.")
    if not ids_destinos:
        raise ErrorNegocio("El paquete debe incluir al menos un destino.")
    destinos = [gestion_destinos.obtener(i) for i in dict.fromkeys(ids_destinos)]
    return Paquete(id=id, nombre=v.texto_obligatorio(nombre, "nombre"), fecha_inicio=inicio,
                   fecha_fin=fin, cupos=v.entero_positivo(cupos, "cupos", minimo=0),
                   precio=v.numero_no_negativo(precio, "precio"), destinos=destinos)


def crear(nombre, inicio, fin, cupos, precio, ids_destinos):
    return paquete_dao.crear(_construir(nombre, inicio, fin, cupos, precio, ids_destinos))


def listar(solo_disponibles=False):
    return paquete_dao.listar(solo_disponibles)


def obtener(paquete_id):
    p = paquete_dao.obtener(paquete_id)
    if p is None:
        raise ErrorNegocio("No existe un paquete con ese ID.")
    return p


def actualizar(paquete_id, nombre, inicio, fin, cupos, precio, ids_destinos):
    obtener(paquete_id)
    paquete_dao.actualizar(_construir(nombre, inicio, fin, cupos, precio, ids_destinos,
                                      paquete_id))


def eliminar(paquete_id):
    obtener(paquete_id)
    if paquete_dao.tiene_reservas(paquete_id):
        raise ErrorNegocio("No se puede eliminar: el paquete tiene reservas asociadas.")
    paquete_dao.eliminar(paquete_id)
