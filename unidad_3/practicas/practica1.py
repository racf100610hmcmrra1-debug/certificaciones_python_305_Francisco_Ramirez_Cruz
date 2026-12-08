plantillas="nombre|{}, edad|{:.2f}, peso| {:.3f}"
nombre="Rosa"
edad=16
peso=56
expresion=plantillas.format(nombre, edad, peso)
print(expresion)