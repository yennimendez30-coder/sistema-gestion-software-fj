
class ErrorSistema(Exception):
    """Excepción general del sistema Software FJ."""
    pass


class ClienteNoValidoError(ErrorSistema):
    """Se genera cuando los datos del cliente no son válidos."""
    pass


class ServicioNoDisponibleError(ErrorSistema):
    """Se genera cuando un servicio no está disponible."""
    pass


class ReservaNoValidaError(ErrorSistema):
    """Se genera cuando una reserva presenta errores."""
    pass

