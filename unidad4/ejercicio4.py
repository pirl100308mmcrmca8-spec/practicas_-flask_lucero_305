texto= input("Divisor de 12:")
try:
    print(12 / int(texto))
except ValueError:
    print("escribe un entero")
except ZeroDivisionError:
    print("El divisor debe ser diferente o")
          