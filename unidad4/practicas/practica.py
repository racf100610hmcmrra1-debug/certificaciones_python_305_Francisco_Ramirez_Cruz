def suma(a,b):
    return a+b
def resta(a,b):
    return a-b
def divicion(a,b):
    return a // b
def multiplicacion(a,b):
    return a*b

try:
    num1=float(input("ingresa tu primer numero: "))
    num2=float(input("ingresa tu segundo numero: "))
  
except ValueError:
    print("debes de escribir solo numeros")
except ZeroDivisionError:
    print("escribe numeros superiores a 0")
else:
    print("suma: ", suma(num1,num2))
    print("resta: ", resta(num1,num2))
    print("divicion: ", divicion(num1,num2))
    print("multiplicacion: ", multiplicacion(num1,num2))
finally:
    print("operaciones completadas")