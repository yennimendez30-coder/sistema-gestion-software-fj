
from modelos.cliente import Cliente
from modelos.servicios import (
    ReservaSala,
    AlquilerEquipo,
    AsesoriaEspecializada
)
from reserva import Reserva
from registro import (
    registrar_evento,
    registrar_error,
    registrar_advertencia
)
from excepciones import (
    ClienteNoValidoError,
    ServicioNoDisponibleError,
    ReservaNoValidaError
)

clientes = []
servicios = []
reservas = []


def ejecutar_sistema():
    print("SISTEMA INTEGRAL DE GESTION - SOFTWARE FJ")

    # 1. Registrar un cliente valido
    try:
        cliente = Cliente(
            "C001", "Carlos Perez",
            "carlos@gmail.com", "3001234567"
        )
        cliente.validar_datos()
        clientes.append(cliente)
        registrar_evento("Cliente valido registrado")
        print("1. Cliente registrado correctamente.")
    except ClienteNoValidoError as error:
        registrar_error(str(error))
        print("Error al registrar cliente:", error)

    # 2. Intentar registrar un cliente invalido
    try:
        cliente_invalido = Cliente(
            "C002", "", "correoincorrecto", "abc"
        )
        cliente_invalido.validar_datos()
        clientes.append(cliente_invalido)
    except ClienteNoValidoError as error:
        registrar_error(str(error))
        print("2. Cliente invalido rechazado.")

    # 3. Crear una reserva de sala
    sala = ReservaSala("Sala de reuniones", 50000)
    servicios.append(sala)
    print("3.", sala.describir())

    # 4. Crear un servicio de alquiler de equipos
    equipo = AlquilerEquipo("Equipo de computo", 30000)
    servicios.append(equipo)
    print("4.", equipo.describir())

    # 5. Crear un servicio de asesoria
    asesoria = AsesoriaEspecializada("Asesoria tecnica", 80000)
    servicios.append(asesoria)
    print("5.", asesoria.describir())

    # 6. Intentar crear un servicio invalido
    try:
        ReservaSala("", -100)
    except ServicioNoDisponibleError as error:
        registrar_error(str(error))
        print("6. Servicio invalido rechazado.")

    # 7. Crear una reserva valida
    try:
        reserva = Reserva(
            "R001", cliente, sala, "10/12/2026", 2
        )
        reservas.append(reserva)
        registrar_evento("Reserva R001 creada")
        print("7. Reserva creada correctamente.")
    except (ReservaNoValidaError, ServicioNoDisponibleError) as error:
        registrar_error(str(error))
        print("Error al crear reserva:", error)

    # 8. Confirmar la reserva
    try:
        reserva.confirmar()
        registrar_evento("Reserva R001 confirmada")
        print("8. Reserva confirmada.")
    except ReservaNoValidaError as error:
        registrar_error(str(error))

    # 9. Procesar la reserva
    try:
        reserva.procesar()
        costo = sala.calcular_costo(reserva.duracion)
        print("9. Reserva procesada. Costo: $", costo)
    except (ReservaNoValidaError, ServicioNoDisponibleError) as error:
        registrar_error(str(error))

    # 10. Crear y cancelar otra reserva
    try:
        reserva2 = Reserva(
            "R002", cliente, asesoria, "11/12/2026", 1
        )
        reservas.append(reserva2)
        reserva2.cancelar()
        registrar_evento("Reserva R002 cancelada")
        print("10. Segunda reserva cancelada.")
    except ReservaNoValidaError as error:
        registrar_error(str(error))

    # Calcular costo con impuesto y descuento
    try:
        total = asesoria.calcular_costo(
            cantidad=2, impuesto=19, descuento=5
        )
    except ServicioNoDisponibleError as error:
        registrar_error(str(error))
    else:
        print("Costo de asesoria con impuesto y descuento: $", total)

    # Probar un servicio no disponible
    try:
        equipo.disponible = False
        equipo.calcular_costo(1)
    except ServicioNoDisponibleError as error:
        registrar_advertencia(str(error))
        print("Servicio no disponible detectado correctamente.")

    # Mostrar resumen y garantizar cierre
    try:
        print("\nRESUMEN DEL SISTEMA")
        print("Clientes registrados:", len(clientes))
        print("Servicios creados:", len(servicios))
        print("Reservas registradas:", len(reservas))
    except Exception as error:
        registrar_error(str(error))
    finally:
        print("Ejecucion del sistema finalizada.")


if __name__ == "__main__":
    ejecutar_sistema()

