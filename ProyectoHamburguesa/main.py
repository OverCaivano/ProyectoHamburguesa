# Archivo principal del programa
# Se aplica el principio *S* de S.O.L.I.D. (Single Responsibility Principle), porque su única responsabilidad es iniciar el flujo del programa y No contiene lógica de negocio ni de presentación.
# Forma parte del patrón *MVC* (Modelo-Vista-Controlador) porque este archivo es el punto de entrada que crea la Vista (View) y el Controlador (Controller) enlazándolos.
# Tambien representa el punto de *abstracción del sistema* ya que oculta los detalles internos de cómo se implementan los modelos o las vistas, limitándose solo a coordinar su inicio.
# Tambien se usan *instancias de clases (objetos) al crear "view" y "controller",


from controller.order_controller import OrderController
from view.console_view import ConsoleView

if __name__ == "__main__":
    # Crea una instancia (objeto) de la Vista
    view = ConsoleView()

    # Crea una instancia (objeto) del Controlador, pasando la vista como dependencia
    controller = OrderController(view)

    # Inicia la ejecución del programa
    controller.run()
