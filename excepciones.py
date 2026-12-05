
class ErrorSistema(Exception):
    """Excepción base del sistema Software FJ."""


class ClienteNoValidoError(ErrorSistema):
    """Error cuando los datos de un cliente no son válidos."""


class ServicioNoDisponibleError(ErrorSistema):
    """Error cuando un servicio no está disponible."""


class ReservaNoValidaError(ErrorSistema):
    """Error cuando una reserva presenta errores."""
