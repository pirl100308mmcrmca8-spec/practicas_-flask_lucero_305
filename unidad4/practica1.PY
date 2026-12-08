try:
    numero1=float(input("ingresa el primer numero"))
    numero2=float(input("ingresa el segundo numero"))
    suma=numero1+numero2
    resta=numero1-numero2
    multiplicacion=numero1*numero2
    divicion=numero1/numero2
except ValueError:
    print("tienes que ingresar numeros")
except ZeroDivisionError:
    print("no se puede dividir entre cero")
else:
    print(f"la suma es {suma}")
    print(F"la resta es {resta}")
    print(f"la multiplicacion es {multiplicacion}")
    print(f"la divicion es {divicion}")
finally:
    print("el programa esta finalizado")