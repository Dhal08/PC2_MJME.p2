import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 2")
# ----------------------------------------------------------------

# Abstracción 2

# Creamos una clase llamada Alumno
class Alumno:
    # Este metodo se ejecuta automaticamente, nombre, nota1 y nota2 es el 
    # dato que recibira el objeto.
    def __init__(self, Nombre, Nota1, Nota2):

        # Se crea el atributo nombre dentro del objeto y se almacena el valor recibido.
        self.Nombre = Nombre
        # Se crea el atributo nota1 dentro del objeto y se almacena el valor recibido.
        self.Nota1 = Nota1
        # Se crea el atributo nota2 dentro del objeto y se almacena el valor recibido.
        self.Nota2 = Nota2

    # Método para mostrar los resultados
    def Mostrar_Promedio(self):

        #Proceso de promedio
        Promedio = (self.Nota1 + self.Nota2) / 2

        return Promedio
    
# Creamos un objeto llamado Alumno2
Alumno1 = Alumno("Katy", 89, 90)

# Mostramos el promedio final
print("Promedio:", Alumno1.Mostrar_Promedio())

# ----------------------------------------------------------------

