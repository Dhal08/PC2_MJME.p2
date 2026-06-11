import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 2")
# ----------------------------------------------------------------

# Polimorfismo

# Creamos una clase llamada Perro.
class Perro:

    # Método que devuelve un sonido
    def Sonido(self):
        # Texto que retornara
        return "Guau"
    
# Creamos una clase llamada gato
class Gato:

    # Método que devuelve un sonido
    def Sonido(self):
        # Texto que retornara
        return "Miau"
    
# Creamos una lista llamada Animales que almacena los objetos de las clases
Animales = [Perro(), Gato()]

# Recorre cada objeto almacenado en la lista
for Animal in Animales:
    # Se ejecuta el método Sonido() de cada ojeto
    print(Animal.Sonido())

# ----------------------------------------------------------------

