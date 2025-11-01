#Se aplica el patron Builder ya que  permite construir las hamburguesas paso a paso.
#Aplica el Principio de Responsabilidad Única (SRP), ya que cada metodo  agrega una parte.
#Tambien aplica Encapsulamiento, el objeto final se crea internamente.

from model.burger import Burger

#Esta clase extiende la clase base Burger para permitir hamburguesas personalizadas con ingredientes adicionales.
#Se aplican:
# - Herencia: CustomBurger hereda de Burger.
# - Encapsulamiento: que mantiene la lista de ingredientes interna.
# - Abstracción: porque ofrece métodos simples (add_ingredient, prepare).
class CustomBurger(Burger):
    def __init__(self, name: str, price: float):
        super().__init__(name, price)
        #Esta es la lista interna de ingredientes
        self.ingredients = []

    def add_ingredient(self, ingredient: str):
        #Este es el metodo público para modificar el estado interno
        #Se aplica el principio SRP, solo agrega un ingrediente)
        self.ingredients.append(ingredient)

    def prepare(self) -> str:
        # Si hay una estrategia de cocción asignada (Strategy Pattern), se utiliza.
        #También usa polimorfismo: different cook() behavior, dependiendo de la estrategia asociada a la instancia.
        #En otras palabras, Prepara la hamburguesa usando la estrategia de cocción si existe, devuelve una cadena que describe el proceso de cocción y lista los ingredientes.
        if self.cook_strategy:
            cooking = self.cook()
        else:
            # Si no hay estrategia, se devuelve una descripción basada en ingredientes.
            if self.ingredients:
                cooking = f"Preparando {self.name} con: {', '.join(self.ingredients)}"
            else:
                cooking = f"Preparando {self.name}"

        # Formateo de la línea de ingredientes (encapsulamiento del estado interno)
        ingredients_line = f"Ingredientes: {', '.join(self.ingredients)}" if self.ingredients else "Ingredientes: Ninguno"
        return f"{cooking}\n{ingredients_line}"


#Aca esta el patron builder que construye hamburguesas personalizadas paso a paso.
# - Encapsula la creación del objeto CustomBurger en _burger.
# - Los metodos devueleven self para permitir encadenamiento
class BurgerBuilder:
    def __init__(self):
        # Se inicializa el builder creando una instancia nueva
        self.reset()

    def reset(self):
        #Se reinicia el estado del builder con una nueva CustomBurger
        self._burger = CustomBurger("Hamburguesa Personalizada", 0.0)

    def add_meat(self):
        #Se agrega carne y ajusta el precio
        self._burger.add_ingredient("Carne")
        self._burger.price += 5
        return self

    def add_cheese(self):
        #Se agrega queso y ajusta el precio
        self._burger.add_ingredient("Queso")
        self._burger.price += 1
        return self

    def add_bacon(self):
        #Se agrega bacon y ajusta el precio
        self._burger.add_ingredient("Bacon")
        self._burger.price += 2
        return self

    def build(self):
        #Se devuelve el objeto construido y se reinicia el builder para reutilizarlo.
        result = self._burger
        self.reset()
        return result
