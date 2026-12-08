from datetime import datetime
fecha = datetime(2026,11,9,14,30)
print(fecha.stritime("%Y-%m-%d %H:%M"))
print("dia de la semana", fecha.weekday)