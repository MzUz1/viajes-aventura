"""Registro de errores inesperados en un archivo (errores.log) para poder revisarlos después."""
import logging
import os

RUTA_LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "errores.log")

logging.basicConfig(filename=RUTA_LOG, level=logging.ERROR, encoding="utf-8",
                    format="%(asctime)s | %(levelname)s | %(message)s")
_logger = logging.getLogger("viajes_aventura")


def registrar_error(contexto: str, error: Exception):
    _logger.error("%s: %s", contexto, error, exc_info=error)
