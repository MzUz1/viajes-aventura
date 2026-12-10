"""Datos iniciales (destinos y paquetes de ejemplo). Se pueden ejecutar varias veces:
solo se agrega lo que todavía no existe (se compara por nombre)."""
from datetime import date, timedelta

from dominio.destino import Destino
from dominio.paquete import Paquete
from persistencia import destino_dao, paquete_dao
from persistencia.crear_db import crear_tablas

DESTINOS = [
    # nombre, país, descripción, costo por persona
    ("Torres del Paine", "Chile", "Trekking W y O entre glaciares, lagos y las torres de granito.", 120000),
    ("San Pedro de Atacama", "Chile", "Valle de la Luna, géiseres del Tatio y lagunas altiplánicas.", 95000),
    ("Pucón", "Chile", "Ascenso al volcán Villarrica, rafting y termas naturales.", 80000),
    ("Isla de Pascua", "Chile", "Moáis, volcán Rano Raraku y playa Anakena.", 150000),
    ("Valle del Elqui", "Chile", "Observatorios astronómicos, viñedos y pueblos de Vicuña y Pisco Elqui.", 45000),
    ("Cusco y Machu Picchu", "Perú", "Ciudad inca, Valle Sagrado y la ciudadela de Machu Picchu.", 160000),
    ("Salar de Uyuni", "Bolivia", "Mayor salar del mundo, isla Incahuasi y lagunas de colores.", 110000),
    ("Bariloche", "Argentina", "Circuito Chico, cerro Catedral y lago Nahuel Huapi.", 100000),
    ("El Calafate", "Argentina", "Glaciar Perito Moreno y navegación en el Lago Argentino.", 115000),
]

PAQUETES = [
    # nombre, destinos, días hasta el inicio, duración (días), cupos, precio por persona
    ("Patagonia Extrema", ["Torres del Paine", "El Calafate"], 45, 8, 12, 890000),
    ("Desierto y Estrellas", ["San Pedro de Atacama", "Salar de Uyuni"], 60, 6, 15, 650000),
    ("Ruta Inca", ["Cusco y Machu Picchu"], 75, 7, 10, 780000),
    ("Aventura en el Sur", ["Pucón", "Bariloche"], 90, 5, 14, 520000),
    ("Elqui Astronómico", ["Valle del Elqui"], 30, 3, 20, 180000),
    ("Rapa Nui Esencial", ["Isla de Pascua"], 120, 5, 8, 950000),
]


def sembrar_destinos() -> int:
    existentes = {d.nombre for d in destino_dao.listar()}
    nuevos = 0
    for nombre, pais, descripcion, costo in DESTINOS:
        if nombre not in existentes:
            destino_dao.crear(Destino(nombre=nombre, pais=pais, descripcion=descripcion,
                                      costo=costo))
            nuevos += 1
    return nuevos


def sembrar_paquetes() -> int:
    destinos = {d.nombre: d for d in destino_dao.listar()}
    existentes = {p.nombre for p in paquete_dao.listar()}
    hoy = date.today()
    nuevos = 0
    for nombre, lugares, desde, duracion, cupos, precio in PAQUETES:
        if nombre in existentes:
            continue
        inicio = hoy + timedelta(days=desde)
        paquete_dao.crear(Paquete(
            nombre=nombre, fecha_inicio=inicio.isoformat(),
            fecha_fin=(inicio + timedelta(days=duracion - 1)).isoformat(),
            cupos=cupos, precio=precio, destinos=[destinos[n] for n in lugares]))
        nuevos += 1
    return nuevos


def sembrar():
    """Crea las tablas si faltan y agrega destinos y paquetes de ejemplo."""
    crear_tablas()
    return sembrar_destinos(), sembrar_paquetes()


if __name__ == "__main__":
    d, p = sembrar()
    print(f"Semillas listas: {d} destinos y {p} paquetes nuevos.")
