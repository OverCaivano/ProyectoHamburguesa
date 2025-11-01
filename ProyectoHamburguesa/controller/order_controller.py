#Esta es la capa "Controller" del patrón *MVC*, ya que coordina la interacción entre la Vista (View) y el Modelo (Model) y tambien controla el flujo del programa y la lógica del pedido
# Se aplica el principio *S* de S.O.L.I.D. (Single Responsibility Principle), ya que esta clase tiene una sola responsabilidad que es manejar la lógica del pedido.
# Tambien se aplica el principio *o* de S.O.L.I.D. (Open/Closed Principle), ya que se pueden agregar nuevas hamburguesas o estrategias sin modificar este código, gracias al uso de los patrones Strategy y Builder.

from model.burger import BeefBurger, ChickenBurger
from model.strategy import GrillStrategy, FryStrategy, OvenStrategy
from model.builder import BurgerBuilder
from model.user import User


class OrderController:
    # El constructor: demuestra el uso de objetos, instancias y constructores
    def __init__(self, view):
        # Encapsula la vista dentro del controlador tambien (se podría hacer privada con __view si se quisiera reforzar encapsulamiento)
        self.view = view

    # Este es el método principal que coordina toda la lógica del pedido
    def run(self):
        # Etapa 1: Solicitar nombre del usuario
        # Se demuestra el uso de objetos e instanciación de la clase User
        username = self.view.get_username()
        user = User(username)
        self.view.show_message(f"Bienvenido {user.username}!\n")


        # Etapa 2: Se muestra el menú y selecciona el tipo de hamburguesa
        choice = self.view.menu()

        # Se Aplica el principio OCP: pueden añadirse nuevos tipos de hamburguesas sin modificar este bloque, solo agregando nuevas clases hijas de Burger.
        if choice == 1:
            burger = BeefBurger()  # Herencia: clase hija de Burger
        elif choice == 2:
            burger = ChickenBurger()  # Herencia: clase hija de Burger
        elif choice == 3:
            # Patrón Builder: se construye una hamburguesa paso a paso
            builder = BurgerBuilder()
            burger = builder.add_meat().add_cheese().add_bacon().build()
        else:
            self.view.show_message("Opción inválida")
            return

        # Etapa 3: Se elege la estrategia de cocción
        # Aca se aplica el patrón STRATEGY y el POLIMORFISMO
        strategy = self.view.choose_strategy()
        burger.set_strategy(strategy)
        # En este punto, la hamburguesa puede ser cocinada de distintas formas, (a la parrilla, frita, al horno...) sin cambiar su código interno.

        # Etapa 4: Se Muestra el proceso y prepara la hamburguesa
        self.view.show_message(burger.prepare())

        # Etapa 5: Se obtiene el nombre de la hamburguesa
        # Aca esta en uso el encapsulamiento, ya que se accede a un atributo posiblemente privado usando getattr.
        burger_name = getattr(burger, "name", None)
        if burger_name is None and hasattr(burger, "get_name"):
            burger_name = burger.get_name()
        if burger_name is None:
            burger_name = type(burger).__name__

        # Etapa 6: Se cocina la hamburguesa según la estrategia elegida
        #Se aplica de el polimorfismo
        self.view.show_message(strategy.cook(burger_name))

        # Etapa 7: Se muestra el precio final
        self.view.show_message(f"Total: ${burger.price}")
