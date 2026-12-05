
from modelos.entidad import Entidad


class Cliente(Entidad):
    """Representa un cliente de Software FJ."""

    def __init__(self, identificador, nombre, correo, telefono):
        super().__init__(identificador)
        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono

    @property
    def nombre(self):
        return self.__nombre

    @property
    def correo(self):
        return self.__correo

    @property
    def telefono(self):
        return self.__telefono

    def validar_datos(self):
        if not self.__nombre.strip():
            raise ValueError("El nombre es obligatorio.")

        if "@" not in self.__correo:
            raise ValueError("El correo electrónico no es válido.")

        if not self.__telefono.isdigit():
            raise ValueError("El teléfono debe contener solo números.")

        return True

    def __str__(self):
        return f"Cliente: {self.__nombre} - {self.__correo}"

