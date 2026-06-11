import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 7")
# ----------------------------------------------------------------

# ATRIBUTOS DE INSTANCIA

# Se crea una clase llamada carro
class Carro:

    # Método que se ejecuta automaticamente cuando se crea un objeto
    # Color es un dato que recibe el objeto
    def __init__(self, color):

        # se crea un atributo de instancia llamado color
        # Se almacena el valor recibido en el parametro color
        self.color = color

# ----------------------------------------------------------------

