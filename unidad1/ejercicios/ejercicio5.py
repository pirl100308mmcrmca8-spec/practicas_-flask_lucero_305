# Ejemplo con x crear un archivo nuevo, si el archivo
# ya existe se genera un error
try:
    with open("grupo_nuevo.txt", "x", encoding="utf-8") as archivo:
        archivo.write("Hola queridos alumnos del 306\n")
        archivo.write("Es un placer programar con ustedes\n")
        print("archivo creado")

except FileExistsError:
    print("el archivo ya existe")