import hashlib
import hmac
import os

from dominio import validadores as v
from dominio.cliente import Cliente
from dominio.errores import ErrorNegocio
from persistencia import cliente_dao

ITERACIONES = 200_000


def _hash(password: str, salt_hex: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt_hex),
                               ITERACIONES).hex()


def registrar(nombre, email, password, rol="cliente") -> int:
    nombre = v.texto_obligatorio(nombre, "nombre")
    email = v.email_valido(email)
    v.password_valida(password)
    salt = os.urandom(16).hex()
    return cliente_dao.crear(nombre, email, _hash(password, salt), salt, rol)


def login(email, password) -> Cliente:
    fila = cliente_dao.buscar_por_email((email or "").strip().lower())
    if fila is None or not hmac.compare_digest(_hash(password, fila["salt"]),
                                               fila["password_hash"]):
        raise ErrorNegocio("Email o contraseña incorrectos.")
    return Cliente(id=fila["id"], nombre=fila["nombre"], email=fila["email"], rol=fila["rol"])
