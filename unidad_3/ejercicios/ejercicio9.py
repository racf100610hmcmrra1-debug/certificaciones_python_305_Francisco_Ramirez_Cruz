"""Eliminar un borrador y avisar si existe"""
import os #permite eliminar un archovo con os.remove()
try:
    #buscar el archivo en carpeta de trabajos e interntarv eliminarlo
    os.remove("asistentes.txt")
except FileExistsError:
    #si python no encuentra este archivo muestra este aviso
    print("El archivo ya no existe")