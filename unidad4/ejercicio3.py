texto=input("¿cuantos boletos nesesitas?")
try:
    cantidad=int(texto)
    print(f"boletos solicitados:{cantidad}")
except ValueError:
    print(f"Escribe un numero entero")
print("Fin del registro")