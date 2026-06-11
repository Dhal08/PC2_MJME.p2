import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 6")
# ----------------------------------------------------------------

# Fundamentos de POO en Python

# Se crea una clase llamada Persona.
# La clase sirve como plantilla para crear objetos de tipo Persona.
class Persona:

    # Este metodo se ejecuta automaticamente, nombre y edad son 
    # datos que recibira el objeto.
    def __init__(self, nombre, edad):

        # Se crea el atributo nombre dentro del objeto y se almacena el valor recibido.
        self.nombre = nombre

        # Se crea el atributo edad dentro del objeto y se almacena el valor recibido.
        self.edad = edad

# Se crea un objeto llamado persona1 utilizando la clase Persona.
# Se envian dos datos al constructor.
Persona1 = Persona("carlos",  30)

print(Persona1.nombre)

# ----------------------------------------------------------------

