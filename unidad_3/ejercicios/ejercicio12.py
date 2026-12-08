from datetime import datetime
fecha = datetime(206, 11, 9, 14, 30)
print(fecha.strftime("%Y-%m-%d %H:%M"))
print("dia de la semana", fecha.weekday())