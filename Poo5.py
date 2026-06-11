import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 5")
# ----------------------------------------------------------------

# Se crea una clase llamada NombreClase
class NombreClase:

    # Método constructor que se ejecuta automaticamente al crear un objeto.
    # atributo1 y atributo2 son parámetros.
    def init(self, atributo1, atributo2):

        # Se crea el atributo y se almacena el valor recibido.
        self.atributo1 = atributo1

        # Se crea el atributo y se almacena el valor recibido.
        self.atributo2 = atributo2

# ----------------------------------------------------------------

