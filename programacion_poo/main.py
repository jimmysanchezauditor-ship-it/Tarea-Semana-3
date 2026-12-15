# Sistema de gestión de mascotas
# Enfoque: Programación Orientada a Objetos

from mascota import Mascota


def pedir_texto(mensaje):
    """Pide un texto y no permite dejarlo vacío."""
    texto = input(mensaje).strip()
    while texto == "":
        print("Este dato no puede quedar vacío.")
        texto = input(mensaje).strip()
    return texto


def pedir_edad():
    """Pide la edad y valida que sea un número entero, cero o mayor."""
    edad = input("Ingrese la edad en años: ").strip()
    while not edad.isdecimal():
        print("Ingrese un número entero válido.")
        edad = input("Ingrese la edad en años: ").strip()
    return int(edad)


def registrar_mascota(numero):
    """Pide los datos y devuelve un objeto de la clase Mascota."""
    print(f"\n=== REGISTRO DE LA MASCOTA {numero} ===")
    nombre = pedir_texto("Ingrese el nombre: ")
    especie = pedir_texto("Ingrese la especie: ")
    edad = pedir_edad()
    return Mascota(nombre, especie, edad)


# Creación de dos objetos
mascota1 = registrar_mascota(1)
mascota2 = registrar_mascota(2)

# Uso del método de cada objeto
print("\n=== MASCOTA 1 ===")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print("\n=== MASCOTA 2 ===")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
