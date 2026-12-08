#creando un matriz
matriz=[
    [5,6,1],#fila 1
    [3,4,2]#fila2
]
#obteniendo el numero total de  filas y columnas
#filas=len (matriz)
#columnas=len(matriz[0])
#ciclo extremo para los indices de las filas(i)
for i in range(0,2):
    #ciclo interno para los indices de las columnas
    for j in range(0,3):
        print(f"posision[{i}][{j}]={matriz[i][j]}")