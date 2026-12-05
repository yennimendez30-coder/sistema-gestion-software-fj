
from modelos.entidad import Entidad
from excepciones import ClienteNoValidoError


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
        if not isinstance(self.__nombre, str) or not self.__nombre.strip():
            raise ClienteNoValidoError("El nombre es obligatorio.")

        if not isinstance(self.__correo, str) or "@" not in self.__correo or "." not in self.__correo.split("@")[-1]:
            raise ClienteNoValidoError("El correo electrónico no es válido.")

        if not isinstance(self.__telefono, str) or not self.__telefono.isdigit() or len(self.__telefono) < 7:
            raise ClienteNoValidoError("El teléfono debe contener al menos 7 números.")

        return True

    def __str__(self):
        return f"Cliente: {self.__nombre} - {self.__correo}"

