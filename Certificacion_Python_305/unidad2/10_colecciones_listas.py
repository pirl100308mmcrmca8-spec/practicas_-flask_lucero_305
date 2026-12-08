carrito=[]#lista vacia
n_productos=int(input("ingresa el numero de productos"))
for i in range(n_productos):
    producto=input("ingresa el producto a tu carrito")
    carrito.append(producto)
print("lista creada correctamente")
carrito[0]="barritas"
print(f"Tu carrito contiene"(carrito))
