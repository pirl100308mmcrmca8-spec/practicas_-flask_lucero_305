colores=["azul","morado","rojo","amarillo","verde"]
color=input("ingresa el color:")#naranja
encontrado=False
for contador in colores:
    print(colores)
    #si el color actual es "rojo", detener el bucle
    if contador==color:
        print("color enconytrado! saliendo del buble")
        encontrado=True
        break
if not encontrado:
    print("el color",color,"no se encontro")