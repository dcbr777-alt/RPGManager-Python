from personaje import Personaje
from interfaces import Equipable

class Arquero(Personaje, Equipable):
    def __init__(self, nombre, nivel):
        # Vida máxima
        vida_max = 75 + nivel * 7
        
        # Constructor padre
        super().__init__(nombre, nivel, vida_max)

        # Atributos propios
        self.flechas = 10 + nivel * 2
        self.alcance = 30

        # Item equipado
        self.itemEquipado = "Arco basico"

    # Ataque
    def atacar(self, objetivo):
        if self.flechas > 0:
            dano = 12 + self.nivel * 4

            # Bonus si tiene mejor arco
            if self.itemEquipado != "Arco basico":
                dano += 5

            self.flechas -= 1

            print(f"{self.nombre} dispara una flecha a {objetivo.nombre} causando {dano} de daño")
            objetivo.recibir_dano(dano)
        else:
            print(f"{self.nombre} no tiene flechas")

    # Tipo
    def get_tipo_personaje(self):
        return "Arquero"

    # Método propio
    def recargar_flechas(self, cantidad):
        self.flechas += cantidad
        print(f"{self.nombre} recargó {cantidad} flechas. Flechas actuales: {self.flechas}")

    # Interface Equipable
    def equipar_item(self, item):
        self.itemEquipado = item
        print(f"{self.nombre} equipó {item}")

    def get_item_equipado(self):
        return self.itemEquipado