def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    raza = input("Ingrese la raza: ")
    edad = input("Ingrese la edad: ")

    return nombre, especie, raza, edad


def mostrar_mascota(nombre, especie, raza, edad):
    print("\n--- INFORMACIÓN DE LA MASCOTA ---")
    print("Nombre :", nombre)
    print("Especie:", especie)
    print("Raza   :", raza)
    print("Edad   :", edad, "años")


# Programa principal
nombre, especie, raza, edad = registrar_mascota()
mostrar_mascota(nombre, especie, raza, edad)