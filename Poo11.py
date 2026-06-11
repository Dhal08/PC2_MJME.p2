import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 2")
# ----------------------------------------------------------------

# Encapsulamiento

# Creamos una clase llamada Cuenta Bancaria
class CuentaBancaria:

    # Este metodo se ejecuta automaticamente, nombre es el 
    # dato que recibira el objeto.
    def Saludar(self, Saldo):

        self._Saldo = Saldo

    # Método para visualizar el saldo almacenado.
    def Mostrar_Saldo(self):

        # Instruccion que muestra elmensaje que hara el objeto
        print(self._Saldo)

# ----------------------------------------------------------------

