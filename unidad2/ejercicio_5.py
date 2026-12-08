carrito=[]
cantidad=int(input("¿cuantos productos quiere agregar al carrito "))
for contador in range(cantidad):
    producto=input(f"ingresa el  producto",(contador+1))
    carrito.append(producto)
print("nTu lista de compra es:")
print(carrito)
