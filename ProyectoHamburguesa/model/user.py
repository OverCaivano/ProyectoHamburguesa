
#Creo la clase User que representa al cliente dentro del sistema.
#Forma parte de la capa "Model" del patrón MVC
#Se aplican estos conceptos:
# - Encapsulamiento: porque el atributo _username es privado y se accede a través de una propiedad (getter).
# - Variables tipadas: ya que el parámetro 'username' se define con tipo str.
# - Constructor (__init__): porque inicializa el estado del objeto.
# - Tambien el Principio de Responsabilidad Única (SRP) ya que esta clase solo se encarga de manejar la información del usuario.

class User:
    def __init__(self, username: str):
        #Constructor: inicializa el atributo privado del usuario.
        #Se utiliza un nombre con guion bajo (_username) para indicar que es un atributo interno.
        self._username = username

    @property
    def username(self):
        #La propiedad getter: que permite acceder al nombre de usuario de forma controlada, sin exponer directamente el atributo interno.
        # Mantiene el principio de encapsulamiento.
        return self._username

