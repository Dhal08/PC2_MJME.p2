import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 8")
# ----------------------------------------------------------------

# ATRIBUTOS DE clase

# SE CREA UNA CLASE LLAMDA CARRO
class Carro:

    # Se crea un atributo de clase llamado ruedas
    # Todos los objetos creados a partir de esta clase compartiran este mismo valor
    ruedas = 4

# Se muestra el valor del atributo de la clase ruedas
# Se accede directamente utilizando el nombre de la clase
print("Cuentas ruedas tiene un Carro: ", + Carro.ruedas)

# ----------------------------------------------------------------

