from excepciones import ReservaError

class Reserva:
    _id = 1

    def __init__(self, cliente, servicio, tiempo):
        if tiempo <= 0:
            raise ReservaError("Tiempo inválido")

        self.id = Reserva._id
        Reserva._id += 1

        self.cliente = cliente
        self.servicio = servicio
        self.tiempo = tiempo
        self.estado = "pendiente"

    def confirmar(self):
        self.estado = "confirmada"

    def cancelar(self):
        self.estado = "cancelada"

    def costo_total(self):
        try:
            return self.servicio.calcular_costo(self.tiempo)
        except Exception as e:
            raise ReservaError("Error al calcular costo") from e

    def __str__(self):
        return f"Reserva {self.id} - Cliente: {self.cliente.get_nombre()} - Estado: {self.estado}"