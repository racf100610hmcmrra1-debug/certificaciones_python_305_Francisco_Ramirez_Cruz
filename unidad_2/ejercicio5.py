carrito=[]
cantidad=int(input("cuantos productos quieres agregar a el carrito?"))
for contador in range(cantidad):
    pruducto=input(f"ingresa el producto{contador+1}")
    carrito.append(pruducto)
    print("\ntu lista de compra es: ")
    print(carrito)