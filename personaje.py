from abc import ABC, abstractmethod

class Personaje(ABC):
    def __init__(self, nombre, nivel, vida_max):
        # Atributos principales
        self.nombre = nombre
        self.nivel = nivel
        self.puntosVidaMax = vida_max
        self.puntosVida = vida_max

    # Método concreto: recibir daño
    def recibir_dano(self, dano):
        self.puntosVida -= dano
        
        # Evita vida negativa
        if self.puntosVida < 0:
            self.puntosVida = 0

        print(f"{self.nombre} recibió {dano} de daño. HP restante: {self.puntosVida}/{self.puntosVidaMax}")

    # Método concreto: verificar si sigue vivo
    def esta_vivo(self):
        return self.puntosVida > 0

    # Método abstracto: cada clase ataca diferente
    @abstractmethod
    def atacar(self, objetivo):
        pass

    # Método abstracto: cada clase tiene un tipo
    @abstractmethod
    def get_tipo_personaje(self):
        pass

    # Mostrar información del personaje
    def __str__(self):
        return f"[{self.get_tipo_personaje()}] {self.nombre} Nv.{self.nivel} | HP: {self.puntosVida}/{self.puntosVidaMax}"