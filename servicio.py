from abc import ABC, abstractmethod
from excepciones import ServicioError

class Servicio(ABC):
    def __init__(self, nombre, precio_base):
        if precio_base <= 0:
            raise ServicioError("Precio inválido")
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, tiempo, descuento=0):
        pass


class Sala(Servicio):
    def calcular_costo(self, horas, descuento=0):
        return (self.precio_base * horas) * (1 - descuento)


class Equipo(Servicio):
    def calcular_costo(self, dias, descuento=0):
        return (self.precio_base * dias) * (1 - descuento)


class Asesoria(Servicio):
    def calcular_costo(self, horas, descuento=0):
        return (self.precio_base * horas * 1.2) * (1 - descuento)