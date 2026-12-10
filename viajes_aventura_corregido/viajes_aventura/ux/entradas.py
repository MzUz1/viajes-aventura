from getpass import getpass

from dominio.errores import ErrorNegocio
from registro_errores import registrar_error


def pedir(texto):
    return input(f"{texto}: ").strip()


def pedir_password(texto="Contraseña"):
    try:
        return getpass(f"{texto}: ")
    except (EOFError, KeyboardInterrupt):
        raise
    except Exception:
        return input(f"{texto}: ")


def pedir_entero(texto):
    valor = pedir(texto)
    try:
        return int(valor)
    except ValueError:
        raise ErrorNegocio("Debes ingresar un número entero.")


def pedir_ids(texto):
    valores = [x for x in pedir(texto).replace(",", " ").split() if x]
    try:
        return [int(x) for x in valores]
    except ValueError:
        raise ErrorNegocio("Los IDs deben ser números separados por coma.")


def mostrar(titulo, items):
    print(f"\n--- {titulo} ---")
    if not items:
        print("(sin registros)")
    for i in items:
        print(i)


def ejecutar(accion):
    """Ejecuta una acción de menú sin cerrar el programa si falla.
    Errores de negocio: se muestran al usuario. Errores inesperados: se guardan en errores.log."""
    try:
        accion()
    except ErrorNegocio as e:
        print(f"\n⚠ {e}")
    except (EOFError, KeyboardInterrupt):
        raise
    except Exception as e:
        registrar_error(f"Error inesperado en {getattr(accion, '__name__', 'acción')}", e)
        print("\n⚠ Ocurrió un error inesperado. Quedó registrado en errores.log.")
