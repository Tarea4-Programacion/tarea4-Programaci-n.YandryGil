from clientes import Cliente
from servicio import Sala, Equipo, Asesoria
from reservas import Reserva
from excepciones import *
from logger import registrar_log

clientes = []
reservas = []


def crear_cliente():
    try:
        nombre = input("Nombre: ")
        email = input("Email: ")
        c = Cliente(nombre, email)
        clientes.append(c)
        print("Cliente creado")
    except Exception as e:
        registrar_log(str(e))
        print("Error:", e)


def listar_clientes():
    for c in clientes:
        print(c)


def crear_reserva():
    try:
        if not clientes:
            raise ReservaError("No hay clientes registrados")

        listar_clientes()
        id_cliente = int(input("Seleccione ID cliente: "))

        cliente = next((c for c in clientes if c.id == id_cliente), None)
        if cliente is None:
            raise ClienteError("Cliente no encontrado")

        print("1. Sala  2. Equipo  3. Asesoria")
        tipo = int(input("Seleccione servicio: "))

        if tipo == 1:
            servicio = Sala("Sala", 50)
        elif tipo == 2:
            servicio = Equipo("Equipo", 30)
        elif tipo == 3:
            servicio = Asesoria("Asesoria", 100)
        else:
            raise ServicioError("Tipo inválido")

        tiempo = int(input("Tiempo: "))

        r = Reserva(cliente, servicio, tiempo)
        r.confirmar()
        reservas.append(r)

        print("Reserva creada. Costo:", r.costo_total())

    except Exception as e:
        registrar_log(str(e))
        print("Error:", e)


def listar_reservas():
    for r in reservas:
        print(r)


def cancelar_reserva():
    try:
        listar_reservas()
        id_reserva = int(input("ID reserva: "))

        r = next((r for r in reservas if r.id == id_reserva), None)
        if r is None:
            raise ReservaError("Reserva no encontrada")

        r.cancelar()
        print("Reserva cancelada")

    except Exception as e:
        registrar_log(str(e))
        print("Error:", e)


# MENÚ
while True:
    print("\n--- SOFTWARE FJ ---")
    print("1. Crear cliente")
    print("2. Listar clientes")
    print("3. Crear reserva")
    print("4. Listar reservas")
    print("5. Cancelar reserva")
    print("6. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        crear_cliente()
    elif opcion == "2":
        listar_clientes()
    elif opcion == "3":
        crear_reserva()
    elif opcion == "4":
        listar_reservas()
    elif opcion == "5":
        cancelar_reserva()
    elif opcion == "6":
        print("Saliendo...")
        break
    else:
        print("Opción inválida")