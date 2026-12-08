#Ejemplo con x crear un archivo nuevo si el archivo ya existe, se genera un error
try:
    with open("asistentes.txt", "x", encoding="utf-8") as archivo:
        archivo.write("Hola alumnos del 306\n")
        archivo.write("es un placer programar con ustedes\n")
    print("archivo creado.")
except FileExistsError:
    print("el archivo ya existe")