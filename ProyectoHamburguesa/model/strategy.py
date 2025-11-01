#Se aplica el Patron Strategy que permite cambiar dinamicamente la forma de cocción de las hamburguesas, sin modificar la clase principal
#Se aplican estos principios:
# - OCP (Open/Closed Principle), ya que el sistema esta abierto a la extension por lo que (se pueden crear nuevas estrategias) pero esta cerrado a la modificacion.
# - Polimorfismo: porque las distintas estrategias implementan el mismo metodo 'cook'  de formas diferentes.
# - Abstracción: porque se define una interfaz común (CookingStrategy) que las estrategias concretas deben implementar.
# - Herencia: porque  las clases concretas heredan de una clase base abstracta.

from abc import ABC, abstractmethod

#Esta es la clase abstracta base que define la interfaz comun para todas las estrategias de cocción.
#Esta clase sirve como "contrato" que asegura que todas las estrategias implementen el método 'cook()'.
class CookingStrategy(ABC):

    @abstractmethod
    def cook(self, burger_name: str) -> str:
        # Las subclases tienen que implementar o definir como se cocina la hamburguesa
        pass

#La estrategia concreta: Parrilla, define la cocción de la hamburguesa a la parrilla.
#Se aplica Polimorfismo:porque redefine el método cook() de forma especifica.
class GrillStrategy(CookingStrategy):
    def cook(self, burger_name: str) -> str:
        return f"{burger_name} a la parrilla: dorada por fuera, jugosa por dentro."


#La estrategia concreta: Frita, define la cocción de la hamburguesa en freidora.
class FryStrategy(CookingStrategy):
    def cook(self, burger_name: str) -> str:
        return f"{burger_name} frita: crujiente, sabrosa y bien dorada."


#La estrategia concreta: Horno, define la cocción de la hamburguesa en horno.
#se aplica el principio Open/Closed Principle(OCP), ya que se agrega una nueva estrategia sin modificar las clases existentes (Burger o CookingStrategy).
class OvenStrategy(CookingStrategy):
    def cook(self, burger_name: str) -> str:
        return f"{burger_name} al horno: cocción uniforme y más saludable."

