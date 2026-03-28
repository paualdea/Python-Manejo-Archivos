# Actividad 1 - Manejo de archivos
import os

archivo = "datos.txt"

# Comprobamos que el fichero exista, sino, lo creamos
if not os.path.exists(archivo):
    with open(archivo, "w"):
        # Creamos el fichero
        pass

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

# Añadimos una linea al fichero y luego mostramos el contenido del fichero
with open(archivo, "a", encoding="utf-8") as fichero:
    # Metemos la nueva linea con write()
    fichero.write(f"{nombre}, {edad} años\n")



