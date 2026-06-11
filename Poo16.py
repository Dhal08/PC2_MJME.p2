import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 2")
# ----------------------------------------------------------------

# Se crea una clase llamada CuentaBancaria.
class CuentaBancaria:

    # Este metodo se ejecuta automaticamente, nombre es el 
    # dato que recibira el objeto.
    def __init__(self, Titular, Saldo = 0):

        # Atributo almacena el nombre del titular.
        self.__Titular = Titular

        # Atributo privado que almacena el saldo.
        self.__Saldo = Saldo

    # Método para depositar dinero.
    def Depositar(self, Cantidad):

        # Suma la cantidad recibida al saldo actual.
        self.__Saldo += Cantidad

        # Muestra un mensaje confirmando el deposito.
        print(f"Deposito de {Cantidad} realizado.")

    # Método para retirar dinero.
    def Retirar(self, Cantidad):

        # Verifica si existe saldo suficiente
        if Cantidad <= self.__Saldo:

            # Resta la cantidad al saldo disponible.
            self.__Saldo -= Cantidad

            # Muestra mensaje de retiro exitoso.
            print(f"Retiro de {Cantidad} realizado.")

        else:

            # Muestra mensaje si el saldo es insuficiente.
            print("Saldo insuficiente.")

    # Metodo para mostrar el saldo actual.
    def Mostrar_saldo(self):

        # Muestra el saldo disponible.
        print(f"Saldo disponible: {self.__Saldo}")

# Se crea un objeto llamado cuenta.
Cuenta = CuentaBancaria("Elizabeth", 100)

# Se deposita 50 al saldo.
Cuenta.Depositar(50)

# Se retiran 30 del saldo.
Cuenta.Retirar(30)

# Se muestra el saldo final.
Cuenta.Mostrar_saldo()

# ----------------------------------------------------------------

