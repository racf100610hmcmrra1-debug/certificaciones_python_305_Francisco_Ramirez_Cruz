#El mapa del tesoro
mapa=[
    [".",".",".","."],
    [".",".","B","."],
    [".",".",".","A"],
    [".",".",".","."]
]
filas=len(mapa)
columnas=len(mapa[0])
#recorriendo la matriz con ciclos an
#Ciclo externo para manejar filas(i)
for i in range(filas):
    for j in range(columnas):
        #verificamos si encontramos el tesoro
        if mapa[i][j]=="A":
            print(f"Tesoro encontrado en la posision [{i}][{j}]")
        if mapa[i][j]=="B":
            print(f"Tesoro encontrado en la posision [{i}][{j}]")
                