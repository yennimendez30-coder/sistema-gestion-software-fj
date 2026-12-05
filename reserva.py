
from datetime import datetime
from excepciones import ReservaNoValidaError, ServicioNoDisponibleError


class Reserva:
    """Gestiona las reservas de clientes y servicios."""

    def __init__(self, identificador, cliente, servicio, fecha, duracion=1):

        if cliente is None or servicio is None:
            raise ReservaNoValidaError(
                "La reserva necesita un cliente y un servicio."
            )

        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ReservaNoValidaError(
                "La duración debe ser mayor que cero."
            )

        try:
            datetime.strptime(fecha, "%d/%m/%Y")
        except (TypeError, ValueError) as error:
            raise ReservaNoValidaError(
                "La fecha debe tener el formato DD/MM/AAAA."
            ) from error

        self.identificador = identificador
        self.cliente = cliente
        self.servicio = servicio
        self.fecha = fecha
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):
        if self.estado != "Pendiente":
            raise ReservaNoValidaError(
                "Solo se pueden confirmar reservas pendientes."
            )

        if not self.servicio.disponible:
            raise ServicioNoDisponibleError(
                "El servicio no está disponible."
            )

        self.estado = "Confirmada"
        return "Reserva confirmada correctamente."

    def cancelar(self):
        if self.estado in ("Cancelada", "Procesada"):
            raise ReservaNoValidaError(
                "No se puede cancelar esta reserva."
            )

        self.estado = "Cancelada"
        return "Reserva cancelada correctamente."

    def procesar(self):
        if self.estado != "Confirmada":
            raise ReservaNoValidaError(
                "La reserva debe estar confirmada."
            )

        try:
            costo = self.servicio.calcular_costo(self.duracion)
        except ServicioNoDisponibleError as error:
            raise ReservaNoValidaError(
                "No fue posible procesar la reserva."
            ) from error

        self.estado = "Procesada"
        return costo

    def mostrar_informacion(self):
        return (
            f"Reserva: {self.identificador}\n"
            f"Cliente: {self.cliente.nombre}\n"
            f"Servicio: {self.servicio.nombre}\n"
            f"Fecha: {self.fecha}\n"
            f"Duración: {self.duracion}\n"
            f"Estado: {self.estado}"
        )

