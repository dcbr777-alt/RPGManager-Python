from personaje import Personaje
from interfaces import Habilidoso, Equipable

class Guerrero(Personaje, Habilidoso, Equipable):
    def __init__(self, nombre, nivel):
        # Vida máxima
        vida_max = 100 + nivel * 10
        
        # Constructor padre
        super().__init__(nombre, nivel, vida_max)

        # Atributos propios
        self.fuerza = 15 + nivel * 3
        self.defensa = 10 + nivel * 2

        # Interfaces
        self.itemEquipado = "Sin equipo"
        self.costoHabilidad = 30

    # Ataque normal
    def atacar(self, objetivo):
        print(f"{self.nombre} golpea a {objetivo.nombre} con fuerza {self.fuerza}")
        objetivo.recibir_dano(self.fuerza)

    # Tipo
    def get_tipo_personaje(self):
        return "Guerrero"

    # Método propio
    def usar_escudo(self):
        print(f"{self.nombre} bloquea con defensa {self.defensa}")

    # Habilidad especial
    def usar_habilidad_especial(self, objetivo):
        print(f"{self.nombre} usa Golpe Devastador sobre {objetivo.nombre}")
        objetivo.recibir_dano(50)

    def get_costo_habilidad(self):
        return self.costoHabilidad

    def get_nombre_habilidad(self):
        return "Golpe Devastador"

    # Equipable
    def equipar_item(self, item):
        self.itemEquipado = item
        print(f"{self.nombre} equipó {item}")

    def get_item_equipado(self):
        return self.itemEquipado