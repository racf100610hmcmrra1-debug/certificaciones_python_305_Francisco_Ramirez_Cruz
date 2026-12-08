#cadenas y concanetacion con (+)
cadena1='Hola'
cadena2='Mundo'
multilinea="""esto es una cadena 
de variables"""
print(cadena1+cadena2+multilinea)
#cadenas y repeticion
eco='Ja'*3
print(eco)
#cabiar una cadena de minuscula a mayuscula
tu_nombre='francisco'
print(tu_nombre.upper())
#cambiar una cadena de mayuscula a minuscula
print(tu_nombre.lower())
frase="Me gusta ciencias"
print(frase.replace("programacion","matematicas"))
#formato de concatenar cadenas con valores(F-String)
edad=16
nombre="Francisco"
mensaje=f"hola, me llamo {nombre} y tengo\n{edad}años"
print(mensaje)
texto= "¡Felicidades por aun continuar en el Cecy!!!!"
cantidad_caracteres=len(texto)
print(cantidad_caracteres)
#Comprobar si un texto contiene una palabra
oracion="aprender python es divertido"
if "python" in oracion:
    print("encontrado")
else:
    print("no esta")
#validar contenido de una cadena
nlista="A1"
print(nlista.isalpha())#true
print(nlista.isdigit())#false