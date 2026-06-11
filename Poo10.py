import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 10")
# ----------------------------------------------------------------

# Métodos con Parametros

# Creamos una clase llamada Persona
class Persona:

    # Este metodo se ejecuta automaticamente, nombre es el 
    # dato que recibira el objeto.
    def Saludar(self, Nombre):

        # Instruccion que muestra el mensaje que hara el objeto
        print(f"Hola, {Nombre} ")

# Se crea un objeto llamado Persona1 utilizando la clase Persona.
Persona1 = Persona()

# Se envia el dato al constructor.
Persona1.Saludar("Elizabeth")

# ----------------------------------------------------------------

