from personaje import Personaje

class Mago(Personaje):
    def __init__(self, nombre, nivel):
        # Vida máxima según taller: 60 + nivel * 5
        vida_max = 60 + nivel * 5
        
        # Constructor padre
        super().__init__(nombre, nivel, vida_max)

        # Atributos propios
        self.manaMax = 80 + nivel * 10
        self.mana = self.manaMax

    # Ataque mágico
    def atacar(self, objetivo):
        if self.mana >= 20:
            dano = 25 + self.nivel * 5
            self.mana -= 20
            print(f"{self.nombre} lanza un hechizo a {objetivo.nombre} causando {dano} de daño")
            objetivo.recibir_dano(dano)
        else:
            print(f"{self.nombre} no tiene suficiente mana")

    # Tipo de personaje
    def get_tipo_personaje(self):
        return "Mago"

    # Método propio
    def recuperar_mana(self, cantidad):
        self.mana += cantidad
        
        if self.mana > self.manaMax:
            self.mana = self.manaMax

        print(f"{self.nombre} recuperó mana. Mana actual: {self.mana}/{self.manaMax}")