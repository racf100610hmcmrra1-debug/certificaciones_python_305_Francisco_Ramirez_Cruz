import random
emociones = [
    "enojo","alegria","tristeza","miedo","sorpresa",
    "verguenza", "asco", "orgullo", "frustracion", "alivio"
]

numeros = list(range(0, 20))
random.shuffle(emociones)

#elegimos un alumno distinto para hacer mimica en cada ronda
actores = random.sample(numeros, len(emociones))
adivinadores_usados = set()

for ronda, (actor, emocion) in enumerate(zip(actores, emociones), start=1):
    candidatos =[
        numero for numero in numeros
        if numero != actor and numero not in adivinadores_usados
    ]

adivinador = random.choice(candidatos)
adivinadores_usados.add(adivinador)

print(f"\nRonda {ronda}")
print(f"hace mimica el numero {actor}")
print(f"adivina el numero {adivinador}")

input("cuando solo el docente o el actor pueda ver la pantalla, pulsa enter.")
print(f"emocion para representar: {emocion}")


input("cuando termine la ronda, pulse enter para continuar")

print("\n¡terminaron las 10 rondas")