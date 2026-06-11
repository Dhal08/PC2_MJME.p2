import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 1")
# ----------------------------------------------------------------

#Se crea una clase llamada carro
class Carro:

    #Constructor de la clase
    def __init__(self, Marca, Modelo):
        
        #Se crea el atributo marca y se guarda el valor
        self.Marca = Marca
        #Se crea el atributo modelo y se guarda el valor
        self.Modelo = Modelo

# Se crea un objeto que utilice la clase
Carro1 = Carro("Toyota ", "Corolla")

# Se imprime el objeto con los atributos almacenados en la clase
# si se coloca un .atributo, solo muestra ese atributo en especifico
print(Carro1.Marca)
print(Carro1.Modelo)

# ----------------------------------------------------------------

