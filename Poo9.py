import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 9")
# ----------------------------------------------------------------

# Metodos de Instancia

# Se crea una clase llamada Perro
class Perro:

    # Un metodo es una funcion que esta adentro de una clase
    def ladrar(self):

    # Esta instruccion muestra el mensaje
        print("Guau")

# Se crea un objeto llamado Perro1
Perro1 = Perro()

# El objeto Perro1 ejecuta el metodo ladrar().
Perro1.ladrar()

# ----------------------------------------------------------------

