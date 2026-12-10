from dominio import validadores as v
from dominio.destino import Destino
from dominio.errores import ErrorNegocio
from persistencia import destino_dao


def _construir(nombre, pais, descripcion, costo, id=None) -> Destino:
    return Destino(id=id, nombre=v.texto_obligatorio(nombre, "nombre"),
                   pais=v.texto_obligatorio(pais, "país"),
                   descripcion=(descripcion or "").strip(),
                   costo=v.numero_no_negativo(costo, "costo"))


def crear(nombre, pais, descripcion, costo):
    return destino_dao.crear(_construir(nombre, pais, descripcion, costo))


def listar():
    return destino_dao.listar()


def obtener(destino_id):
    d = destino_dao.obtener(destino_id)
    if d is None:
        raise ErrorNegocio("No existe un destino con ese ID.")
    return d


def actualizar(destino_id, nombre, pais, descripcion, costo):
    obtener(destino_id)
    destino_dao.actualizar(_construir(nombre, pais, descripcion, costo, destino_id))


def eliminar(destino_id):
    obtener(destino_id)
    destino_dao.eliminar(destino_id)
