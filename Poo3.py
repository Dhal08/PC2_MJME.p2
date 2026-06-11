import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 3")
# ----------------------------------------------------------------

# Atributos

# se crea un clase llamada perro
class Perro:

    # metodo ejecutado automaticamente cuando se crea un objeto
    def __init__(self, Nombre, Raza):

        # Se crea el atributo dntro del objeto
        self.Nombre = Nombre

        # Se crea el atributo dntro del objeto
        self.Raza = Raza

Perro1 = Perro("Ajonjolí",  "Bull terrier")

print(Perro1.Nombre)
print(Perro1.Raza)

# ----------------------------------------------------------------

