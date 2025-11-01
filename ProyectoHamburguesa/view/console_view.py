#Esta es la capa "view" del patron MVC, ya que es responsable de la interacción con el usuario por consola.
#Aplica el Principio de Responsabilidad Única (SRP), ya que solo muestra información y recibe entradas del usuario. No contiene lógica de negocio ni de control, solo se encarga de la interfaz textual.

from model.strategy import GrillStrategy, FryStrategy, OvenStrategy


class ConsoleView:
    #Este es el metodo para solicitar el nombre del usuario
    # Demuestra entrada por consola (input)
    def get_username(self):
        return input("Ingrese su nombre de usuario: ")

    #Se muestra el menú principal de selección de hamburguesas
    #Permite al usuario elegir qué tipo de hamburguesa desea
    def menu(self):
        print("\n--- Menú de Hamburguesas ---")
        print("1. Hamburguesa de Carne")
        print("2. Hamburguesa de Pollo")
        print("3. Hamburguesa Personalizada")
        try:
            #Se intenta convertir la entrada en un número entero
            return int(input("Seleccione una opción: "))
        except ValueError:
            #Manejo de error: si el usuario ingresa algo no numérico, se devuelve 0
            return 0

    #Permite al usuario elegir el método de cocción
    #Aca se aplica el patron Strategy, se devuelve una instancia de la estrategia seleccionada
    #En otras palabras, permite al usuario elegir el metodo de coccion y de devuelve la estrategia correspondiente.
    def choose_strategy(self):
        print("\nSeleccione el método de cocción:")
        print("1. A la parrilla")
        print("2. Frita")
        print("3. Al horno")

        try:
            option = int(input("Ingrese una opción: "))
        except ValueError:
            #Si el usuario ingresa un valor no válido, se usa un valor por defecto
            option = 0

        #Retorna una instancia de la estrategia seleccionada
        #(Patrón Strategy: se aplica polimorfismo)
        if option == 1:
            return GrillStrategy()
        elif option == 2:
            return FryStrategy()
        else:
            #Por defecto se elige la estrategia de horno
            return OvenStrategy()

    #Se muestra un mensaje al usuario
    #Muestra un mensaje en pantalla
    def show_message(self, message: str):
        print(message)
