
from datetime import datetime
from excepciones import ReservaNoValidaError


class Reserva:
    """Gestiona las reservas de clientes y servicios."""

    def __init__(self, identificador, cliente, servicio, fecha):
        if cliente is None or servicio is None:
            raise ReservaNoValidaError(
                "La reserva necesita un cliente y un servicio."
            )

        self.identificador = identificador
        self.cliente = cliente
        self.servicio = servicio
        self.fecha = fecha
        self.estado = "Pendiente"

    def confirmar(self):
        if self.estado != "Pendiente":
            raise ReservaNoValidaError(
                "Solo se pueden confirmar reservas pendientes."
            )

        self.estado = "Confirmada"
        return "Reserva confirmada correctamente."

    def cancelar(self):
        if self.estado == "Cancelada":
            raise ReservaNoValidaError(
                "La reserva ya está cancelada."
            )

        self.estado = "Cancelada"
        return "Reserva cancelada correctamente."

    def procesar(self):
        if self.estado != "Confirmada":
            raise ReservaNoValidaError(
                "La reserva debe estar confirmada para procesarse."
            )

        costo = self.servicio.calcular_costo()
        self.estado = "Procesada"
        return costo

    def mostrar_informacion(self):
        return (
            f"Reserva: {self.identificador}\n"
            f"Cliente: {self.cliente.nombre}\n"
            f"Servicio: {self.servicio.nombre}\n"
            f"Fecha: {self.fecha}\n"
            f"Estado: {self.estado}"
        )

