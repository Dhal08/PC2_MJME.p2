import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 2")
# ----------------------------------------------------------------

# Abstracción

# Creamos una clase llamada Cuenta Bancaria
class CuentaBancaria:

    # Este metodo se ejecuta automaticamente, saldo es el 
    # dato que recibira el objeto.
    def __init__(self, Saldo):

        self.__Saldo = Saldo

    # Método para visualizar el saldo almacenado.
    def Depositar(self, Cantidad):

        # Proceso
        self.__Saldo += Cantidad

        # Instruccion que muestra el mensaje que hara el objeto
        print("Déposito realizado correctamente.")

    # Método publico para consultar el saldo
    def Consultar_Saldo(self):

        # Devuelve el saldo actual
        return self.__Saldo
    
# Creamos un objeto llamado Cuenta
Cuenta = CuentaBancaria(1000)

# Depositamos el dinero en el objeto
Cuenta.Depositar(500)

# Consultamos el saldo final
print("Saldo actual:", Cuenta.Consultar_Saldo())

# ----------------------------------------------------------------

