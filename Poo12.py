import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 2")
# ----------------------------------------------------------------

# Herencia

# Creamos una clase llamada Animal
class Animal:
    # Método que devuelve un sonido genérico
    def Sonido(self):

        # Texto genérico que retornara
        return "Sonido Genérico"
    
# Creamos una clase llamada Perro que extiende de la clase Animal
class Perro(Animal):

    # Método que devuelve el sonido de esta herencia
    def Sonido(self):
        # En vez de returnar el sonido genérico, retorna el sonido del perro
        return "Guau"
    
# Creamos un objeto llamado Perro1 de la clase perro
Perro1 = Perro()

# Ejecutamos el método sonido del objeto, se ejecuta el de la clase perro 
# y no el de animal ya que perro tiene su propio método.

print(Perro1.Sonido())

# ----------------------------------------------------------------

