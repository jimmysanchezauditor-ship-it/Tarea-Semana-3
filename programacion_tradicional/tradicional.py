# Sistema de gestión de mascotas
# Enfoque: Programación Tradicional (variables y funciones)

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

def registrar_mascota():
    """Registra los datos de una mascota ingresados por teclado."""
    print("=== REGISTRO DE MASCOTA ===")
    nombre = pedir_texto("Ingrese el nombre: ")
    especie = pedir_texto("Ingrese la especie: ")
    edad = pedir_edad()
    return nombre, especie, edad

def mostrar_mascota(nombre, especie, edad):
    """Muestra la información de la mascota de forma organizada."""
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")


# Ejecución del programa
nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)
