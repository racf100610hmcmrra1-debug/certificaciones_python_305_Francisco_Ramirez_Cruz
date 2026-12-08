#abrir el archivo en modo escritura y escribimos dos nomnbres
with open("asistentes.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Ana\nLuis\n")
#agregar una linea sin sobre escribir el contenido
with open("asistentes.txt", "a", encoding="utf-8") as archivo:
    archivo.write("Marta\n")
#abrimos el archivo en mod lectura y leemos su contenido
with open("asistentes.txt", "r", encoding="utf-8") as archivo:
    #leemos el contenido del archivo y lo mostramos en la pantalla
    for linea in archivo:
        print(linea.rstrip("\n"))