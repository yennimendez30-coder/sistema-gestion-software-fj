
import logging
from pathlib import Path

# Guarda logs.txt en la carpeta principal del proyecto.
RUTA_LOG = Path(__file__).resolve().parent / "logs.txt"

logging.basicConfig(
    filename=RUTA_LOG,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
    force=True
)

def registrar_evento(mensaje):
    logging.info(mensaje)

def registrar_error(mensaje):
    logging.error(mensaje)

def registrar_advertencia(mensaje):
    logging.warning(mensaje)
