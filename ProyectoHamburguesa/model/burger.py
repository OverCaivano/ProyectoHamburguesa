#Esta es la capa "Model" del patrón MVC, ya que define las clases base y derivadas para las hamburguesas. Esta capa representa la "lógica de negocio" del sistema.
#Aplica el Principio de Responsabilidad Única (SRP), ya que cada clase gestiona unicamente los datos y comportamientos de una hamburguesa.
from typing import List, Optional

#La clase base "Burger" representa una hamburguesa genérica con nombre, precio y una estrategia de cocción configurable.
#Se aplican estos conceptos:
# - Abstracción: porque define una interfaz general para todas las hamburguesas.
# - Encapsulamiento: porque los atributos name, price y cook_strategy se manejan internamente mediante metodos.
# - Polimorfismo: porque el metodo cook() puede comportarse distinto según la estrategia asignada.
# - Principio SRP: Esta clase solo maneja la lógica del modelo Burger.
class Burger:
    def __init__(self, name: str, price: float):
        # Atributos básicos del modelo
        self.name = name
        self.price = price
        self.cook_strategy = None  # Estrategia de cocción (se asigna externamente)

    def set_strategy(self, strategy) -> None:
        #Se aplica el patrón Strategy al permitir cambiar el metodo de cocción en el momento de la ejecucion.
        self.cook_strategy = strategy

    def cook(self) -> str:
        # Polimorfismo: dependiendo del tipo de estrategia, se ejecutara un comportamiento distinto.
        if self.cook_strategy:
            #Se pasa el nombre de la hamburguesa al método 'cook' de la estrategia.
            return self.cook_strategy.cook(self.name)
        else:
            # Este es el caso por defecto cuando no hay estrategia configurada.
            return f"{self.name} está lista (sin método de cocción definido)."

    def prepare(self) -> str:
        """
        Método público que el controlador espera.
        Prepara (o inicia) la cocción usando la estrategia asignada.
        """
        #Se llama internamente al método 'cook()', garantizando que todas las clases hijas mantengan la misma forma de preparacion.
        return self.cook()

    def __str__(self) -> str: 
        #Este es el metodo especial que devuelve una representacion que se pueda leer, del objeto Burger cuando se imprime o convierte a cadena, lo que facilita la visualización de la informacion en la capa de Vista.
        return f"{self.name} - ${self.price}"


#Estas son las clases concretas que heredan de Burger
#Se aplica Herencia, ya que estas subclases reutilizan la estructura y metodos de la clase base Burger, pero con valores especificos.
#También aplican el principio Open/Closed (OCP), ya que se extiende el comportamiento sin modificar la clase base.

class BeefBurger(Burger):
    def __init__(self):
        #Aca se llama al constructor de la clase base con valores especificos
        super().__init__("Hamburguesa de Carne", 1500)


class ChickenBurger(Burger):
    def __init__(self):
        super().__init__("Hamburguesa de Pollo", 1300)


class CustomBurger(Burger):
    def __init__(self):
        super().__init__("Hamburguesa Personalizada", 2000)

