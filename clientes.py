from excepciones import ClienteError

class Cliente:
    _id = 1

    def __init__(self, nombre, email):
        if not nombre:
            raise ClienteError("Nombre inválido")
        if "@" not in email:
            raise ClienteError("Email inválido")

        self.id = Cliente._id
        Cliente._id += 1

        self.__nombre = nombre
        self.__email = email

    def get_nombre(self):
        return self.__nombre

    def __str__(self):
        return f"[{self.id}] {self.__nombre} - {self.__email}"