from datetime import datetime

from dominio.errores import ErrorNegocio

FORMATO_FECHA = "%Y-%m-%d"


def texto_obligatorio(valor, campo):
    valor = (valor or "").strip()
    if not valor:
        raise ErrorNegocio(f"El campo '{campo}' es obligatorio.")
    return valor


def numero_no_negativo(valor, campo):
    try:
        numero = float(str(valor).replace(",", "."))
    except ValueError:
        raise ErrorNegocio(f"'{campo}' debe ser un número.")
    if numero < 0:
        raise ErrorNegocio(f"'{campo}' no puede ser negativo.")
    return numero


def entero_positivo(valor, campo, minimo=1):
    try:
        numero = int(valor)
    except ValueError:
        raise ErrorNegocio(f"'{campo}' debe ser un número entero.")
    if numero < minimo:
        raise ErrorNegocio(f"'{campo}' debe ser al menos {minimo}.")
    return numero


def fecha_valida(valor, campo):
    try:
        datetime.strptime(valor.strip(), FORMATO_FECHA)
    except ValueError:
        raise ErrorNegocio(f"'{campo}' debe tener formato AAAA-MM-DD.")
    return valor.strip()


def email_valido(valor):
    valor = texto_obligatorio(valor, "email").lower()
    if "@" not in valor or "." not in valor.split("@")[-1]:
        raise ErrorNegocio("El email no tiene un formato válido.")
    return valor


def password_valida(valor):
    if len(valor or "") < 6:
        raise ErrorNegocio("La contraseña debe tener al menos 6 caracteres.")
    return valor
