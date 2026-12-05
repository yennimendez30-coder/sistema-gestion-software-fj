
from abc import ABC, abstractmethod
from excepciones import ServicioNoDisponibleError


class Servicio(ABC):
    """Clase abstracta para los servicios de Software FJ."""

    def __init__(self, nombre, precio_base, disponible=True):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ServicioNoDisponibleError(
                "El nombre del servicio es obligatorio."
            )

        if not isinstance(precio_base, (int, float)) or precio_base <= 0:
            raise ServicioNoDisponibleError(
                "El precio debe ser mayor que cero."
            )

        self.nombre = nombre
        self.precio_base = precio_base
        self.disponible = disponible

    def validar_parametros(self, cantidad):
        if not self.disponible:
            raise ServicioNoDisponibleError(
                "El servicio no está disponible."
            )

        if not isinstance(cantidad, (int, float)) or cantidad <= 0:
            raise ServicioNoDisponibleError(
                "La cantidad debe ser mayor que cero."
            )

    @abstractmethod
    def calcular_costo(self, cantidad=1, impuesto=0, descuento=0):
        pass

    @abstractmethod
    def describir(self):
        pass


class ReservaSala(Servicio):

    def calcular_costo(self, cantidad=1, impuesto=0, descuento=0):
        self.validar_parametros(cantidad)
        return round(
            self.precio_base * cantidad *
            (1 + impuesto / 100) * (1 - descuento / 100), 2
        )

    def describir(self):
        return f"Reserva de sala: {self.nombre}. Precio: ${self.precio_base}"


class AlquilerEquipo(Servicio):

    def calcular_costo(self, cantidad=1, impuesto=0, descuento=0):
        self.validar_parametros(cantidad)
        return round(
            self.precio_base * cantidad *
            (1 + impuesto / 100) * (1 - descuento / 100), 2
        )

    def describir(self):
        return f"Alquiler de equipo: {self.nombre}. Precio: ${self.precio_base}"


class AsesoriaEspecializada(Servicio):

    def calcular_costo(self, cantidad=1, impuesto=0, descuento=0):
        self.validar_parametros(cantidad)
        return round(
            self.precio_base * cantidad *
            (1 + impuesto / 100) * (1 - descuento / 100), 2
        )

    def describir(self):
        return f"Asesoría especializada: {self.nombre}. Precio: ${self.precio_base}"

