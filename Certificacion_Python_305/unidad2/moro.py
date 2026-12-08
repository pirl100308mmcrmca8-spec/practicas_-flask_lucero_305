def mostrar_pares(numeros):
    for numero in numeros:
        if numero % 2 == 0:
            print(numero)
    print("Revisión terminada")

# Llamada a la función con una lista de prueba
mostrar_pares([-2, -3, 3, 4, 5])