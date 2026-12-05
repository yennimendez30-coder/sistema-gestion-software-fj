
from abc import ABC, abstractmethod


class Servicio(ABC):
    """Clase abstracta para los servicios de Software FJ."""

    def __init__(self, nombre, precio_base):
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, cantidad=1):
        pass


class ReservaSala(Servicio):
    def calcular_costo(self, cantidad=1):
        return self.precio_base * cantidad


class AlquilerEquipo(Servicio):
    def calcular_costo(self, cantidad=1):
        return self.precio_base * cantidad


class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, cantidad=1):
        return self.precio_base * cantidad

