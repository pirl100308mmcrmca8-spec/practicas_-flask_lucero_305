 # Creando un diccionario en Python
persona = {
    "nombre": "sofia",
    "edad": 28,
    "profesion": "ingenieria",
    "estudiante": False
}
print(persona)
# Accediendo a un valor específico
print(persona["profesion"])
# Se puede usar el método .get()
# Es útil porque no da error si la clave no existe
print(persona.get("edad"))
# Modificar un valor existente
persona["edad"] = 29
print(persona.get("edad"))
# Agregar un par (clave:valor)
persona["ciudad"] = "san pepe ranch"
print(persona)
# Recorrer un diccionario con un bucle
for clave, valor in persona.items():
    print(f"{clave}:{valor}")