dias_permitidos = ("lunes", "miercoles", "viernes")
dias_sin_servicio = ("martes", "jueves", "sabado", "domingo")

print("Días de atención para préstamos:")
for indice, dia in enumerate(dias_permitidos):
    print(f"[{indice}] {dia}")

dia_solicitado = input("\nIngresa el día en que deseas solicitar el préstamo: ").lower()

dia_solicitado = dia_solicitado.replace("é", "e").replace("á", "a")

if dia_solicitado in dias_permitidos:
    print(f"Solicitud permitida: se atiende los {dia_solicitado}.")
elif dia_solicitado in dias_sin_servicio:
    print(f"Ese día no hay servicio: los {dia_solicitado} no se atienden préstamos.")
else:
    print("Día no válido. Escribe un día de la semana, por ejemplo: lunes.")