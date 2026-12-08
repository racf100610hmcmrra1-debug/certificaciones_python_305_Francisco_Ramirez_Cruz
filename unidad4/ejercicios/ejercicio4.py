texto= input("divisor e 12: ")
try:
    print(12 / int(texto))
except ValueError:
    print("escribe un numero entero")
except ZeroDivisionError:
    print("el divisor debe de ser diferente de 0")