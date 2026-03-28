# Actividad 1 - Manejo de archivos

# Pedimos por input() los datos del usuario
nombre = input("Introduzca su nombre: ")

# Creamos una estructura de control por si el usuario no introduce un entero
try:
    edad = int(input("Introduzca su edad: "))

    # Comprobamos que sea una edad real
    if not 0 < edad <= 120:
        raise ValueError

# Capturamos el error lanzado si no introducimos un dato correcto (ValueError)
except ValueError:
    print("\nIntroduce una edad correcta")

