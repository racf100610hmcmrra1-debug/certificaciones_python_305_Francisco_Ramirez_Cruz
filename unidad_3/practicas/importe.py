precio=float(input("ingresa el precio unitario: "))
cantidad=int(input("ingresa la cantidad: "))
importe=precio*cantidad
print("el importe total es:${:.2f}".format(importe))