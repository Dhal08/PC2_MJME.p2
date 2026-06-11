import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 4")
# ----------------------------------------------------------------

# Métodos

# Creamos una clase llamada Perro
class Perro:

    # Método llamado ladrar, es una funcion dentro de una clase
    def Ladrar(self):

        # Instruccion que muestra elmensaje que hara el objeto
        print("No soy perro pero Guau")

# ----------------------------------------------------------------

