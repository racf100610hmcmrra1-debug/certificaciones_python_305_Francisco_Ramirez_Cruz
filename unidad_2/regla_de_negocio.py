def productos(a,b,c):
    return a + b + c
resultado= productos(45,55,35)
print(f"El la suma de los productos es: {resultado}")

def IVA(resultado):
    return resultado*0.16
iva= IVA(resultado)
print(f"El IVA de los productos es: {iva}")

def total(resultado):
    return resultado,IVA
print(f"El total neto y el iva es: {resultado + iva}")