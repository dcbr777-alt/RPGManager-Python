from abc import ABC, abstractmethod

# Interface Habilidoso
class Habilidoso(ABC):

    @abstractmethod
    def usar_habilidad_especial(self, objetivo):
        pass

    @abstractmethod
    def get_costo_habilidad(self):
        pass

    @abstractmethod
    def get_nombre_habilidad(self):
        pass


# Interface Equipable
class Equipable(ABC):

    @abstractmethod
    def equipar_item(self, item):
        pass

    @abstractmethod
    def get_item_equipado(self):
        pass


# Interface Sanador
class Sanador(ABC):

    @abstractmethod
    def sanar(self, objetivo):
        pass

    @abstractmethod
    def get_potencia_sanacion(self):
        pass