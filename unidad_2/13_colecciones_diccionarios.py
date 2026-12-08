#creando un diccionario en python
persona={
    "nombre":"sofia",
    "edad":28,
    "profecion":"ingenieria",
    "estudiante":False
}
print(persona)
#axede aun valor especifico
print(persona["profecion"])
#se puede usar el metod get()
#es util por wue no da error si la clave no existe
print(persona.get("edad"))
#modifica el valor existente
persona["edad"]=29
print(persona.get("edad"))
#agregar un par (clave:valor)
persona["ciudad"]="san pepe ranch"
print(persona)
#recorrer un diccionario con un bucle
for clave,valor in persona.items():
    print(f"{clave}:{valor}")