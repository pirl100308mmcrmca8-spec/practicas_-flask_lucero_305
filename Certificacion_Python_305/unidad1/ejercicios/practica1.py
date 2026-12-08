#Definir texto base con {}
plantilla="|nombre|{}|edad|{}|peso|{:.2f}"
nombre="sol"
edad=14
peso=45
expresion=plantilla.format(nombre, edad, peso)
print(expresion)