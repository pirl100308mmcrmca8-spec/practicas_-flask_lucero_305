calificaciones = []

for i in range(3):
    nota = float(input("Ingresa una calificación (0-10): "))
    calificaciones.append(nota)

print("Lista:", calificaciones)

promedio = sum(calificaciones) / 3
print("Promedio:", promedio)

if promedio >= 6:
    print("Aprobado")
else:
    print("Reprobado")