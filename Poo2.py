import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 2")
# ----------------------------------------------------------------

# Clase

# Creamos una clase llamada Perro
class Perro:
    # Indica que la plase esta vacía, sin atributos o métodos
    pass

Perro1 = Perro()

print(Perro1)

# ----------------------------------------------------------------

