texto = input("numero entero: ")
try:
    numero = int(texto)
except ValueError:
    print("el dato no es un entero")
else:
    print(f"eldoble es {numero*2}")