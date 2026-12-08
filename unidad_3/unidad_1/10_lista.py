try:
    materias=["programacion","filosofia","Matematicas","ingles"]
    print(materias[0])
    materias.append("lengua y comunicacion")
    print(materias)
    materias[1]="biologia"
    print(materias)
    materias.remove("Matematicas")
    print(materias)
except IndexError:
    print("indice correcto")