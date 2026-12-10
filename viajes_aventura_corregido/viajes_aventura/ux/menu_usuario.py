from dominio import permisos
from servicios import (autenticacion, gestion_destinos, gestion_paquetes,
                       gestion_reservas)
from ux.entradas import (ejecutar, mostrar, pedir, pedir_entero, pedir_ids,
                         pedir_password)


def _con_permiso(cliente, permiso, accion):
    """Envuelve una acción para que solo se ejecute si el rol tiene el permiso."""
    def protegida():
        permisos.exigir(cliente, permiso)
        accion()
    protegida.__name__ = getattr(accion, "__name__", "accion")
    return protegida


# ---------- Destinos (admin) ----------
def _crear_destino():
    gestion_destinos.crear(pedir("Nombre"), pedir("País"), pedir("Descripción"), pedir("Costo"))
    print("Destino creado.")


def _editar_destino():
    mostrar("Destinos", gestion_destinos.listar())
    i = pedir_entero("ID a editar")
    gestion_destinos.actualizar(i, pedir("Nombre"), pedir("País"), pedir("Descripción"),
                                pedir("Costo"))
    print("Destino actualizado.")


def _eliminar_destino():
    mostrar("Destinos", gestion_destinos.listar())
    gestion_destinos.eliminar(pedir_entero("ID a eliminar"))
    print("Destino eliminado.")


def menu_destinos():
    opciones = {"1": lambda: mostrar("Destinos", gestion_destinos.listar()),
                "2": _crear_destino, "3": _editar_destino, "4": _eliminar_destino}
    _submenu("GESTIÓN DE DESTINOS",
             ["1. Listar", "2. Crear", "3. Editar", "4. Eliminar", "0. Volver"], opciones)


# ---------- Paquetes (admin) ----------
def _datos_paquete():
    mostrar("Destinos disponibles", gestion_destinos.listar())
    return (pedir("Nombre del paquete"), pedir("Fecha inicio (AAAA-MM-DD)"),
            pedir("Fecha fin (AAAA-MM-DD)"), pedir("Cupos"), pedir("Precio por persona"),
            pedir_ids("IDs de destinos (separados por coma)"))


def _crear_paquete():
    gestion_paquetes.crear(*_datos_paquete())
    print("Paquete creado.")


def _editar_paquete():
    mostrar("Paquetes", gestion_paquetes.listar())
    i = pedir_entero("ID a editar")
    gestion_paquetes.actualizar(i, *_datos_paquete())
    print("Paquete actualizado.")


def _eliminar_paquete():
    mostrar("Paquetes", gestion_paquetes.listar())
    gestion_paquetes.eliminar(pedir_entero("ID a eliminar"))
    print("Paquete eliminado.")


def menu_paquetes():
    opciones = {"1": lambda: mostrar("Paquetes", gestion_paquetes.listar()),
                "2": _crear_paquete, "3": _editar_paquete, "4": _eliminar_paquete}
    _submenu("GESTIÓN DE PAQUETES",
             ["1. Listar", "2. Crear", "3. Editar", "4. Eliminar", "0. Volver"], opciones)


# ---------- Reservas ----------
def _reservar(cliente):
    mostrar("Paquetes disponibles", gestion_paquetes.listar(solo_disponibles=True))
    r = gestion_reservas.reservar(cliente.id, pedir_entero("ID del paquete"),
                                  pedir("Cantidad de personas"))
    print(f"Reserva confirmada. Total a pagar: ${r.total:,.0f}")


def _cancelar(cliente):
    if cliente.es_admin:
        mostrar("Reservas", gestion_reservas.todas())
    else:
        mostrar("Tus reservas", gestion_reservas.historial(cliente.id))
    gestion_reservas.cancelar(cliente.id, pedir_entero("ID de la reserva a cancelar"),
                              es_admin=cliente.es_admin)
    print("Reserva cancelada.")


# ---------- Menús por rol ----------
def _submenu(titulo, lineas, opciones):
    while True:
        print(f"\n=== {titulo} ===")
        print("\n".join(lineas))
        op = pedir("Opción")
        if op == "0":
            return
        if op in opciones:
            ejecutar(opciones[op])
        else:
            print("Opción inválida.")


def menu_admin(cliente):
    p = lambda permiso, accion: _con_permiso(cliente, permiso, accion)
    opciones = {
        "1": p("gestionar_destinos", menu_destinos),
        "2": p("gestionar_paquetes", menu_paquetes),
        "3": p("ver_todas_reservas",
               lambda: mostrar("Todas las reservas", gestion_reservas.todas())),
        "4": p("cancelar_reservas", lambda: _cancelar(cliente)),
    }
    _submenu(f"PANEL ADMINISTRADOR ({cliente.nombre})",
             ["1. Destinos", "2. Paquetes", "3. Ver todas las reservas",
              "4. Cancelar una reserva", "0. Cerrar sesión"], opciones)


def menu_cliente(cliente):
    p = lambda permiso, accion: _con_permiso(cliente, permiso, accion)
    opciones = {
        "1": p("ver_paquetes", lambda: mostrar(
            "Paquetes disponibles", gestion_paquetes.listar(solo_disponibles=True))),
        "2": p("reservar", lambda: _reservar(cliente)),
        "3": p("ver_historial", lambda: mostrar(
            "Historial de reservas", gestion_reservas.historial(cliente.id))),
        "4": p("cancelar_reservas", lambda: _cancelar(cliente)),
    }
    _submenu(f"MENÚ CLIENTE ({cliente.nombre})",
             ["1. Ver paquetes disponibles", "2. Reservar un paquete",
              "3. Mi historial de reservas", "4. Cancelar una reserva",
              "0. Cerrar sesión"], opciones)


# ---------- Menú principal ----------
def _login():
    cliente = autenticacion.login(pedir("Email"), pedir_password())
    print(f"\nBienvenido/a, {cliente.nombre}.")
    (menu_admin if cliente.es_admin else menu_cliente)(cliente)


def _registro():
    autenticacion.registrar(pedir("Nombre"), pedir("Email"),
                            pedir_password("Contraseña (mín. 6 caracteres)"))
    print("Registro exitoso. Ya puedes iniciar sesión.")


def menu_principal():
    while True:
        print("\n=== VIAJES AVENTURA ===\n1. Iniciar sesión\n2. Registrarse\n0. Salir")
        op = pedir("Opción")
        if op == "1":
            ejecutar(_login)
        elif op == "2":
            ejecutar(_registro)
        elif op == "0":
            print("¡Hasta pronto!")
            return
        else:
            print("Opción inválida.")
