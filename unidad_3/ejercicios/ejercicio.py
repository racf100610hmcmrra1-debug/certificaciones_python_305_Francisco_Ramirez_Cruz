#se muestra texto base con {}
plantillas="{}|Subtotal|{:.2f}"
cliente="luis"
subtotal=300.60
expresion=plantillas.format(cliente, subtotal)
print(expresion)