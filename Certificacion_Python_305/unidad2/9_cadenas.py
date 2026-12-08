#cadenas y concatenacion con (+)
cadena1='hola'
cadena2="mundo"
multilinea="""esto es una cadena
de varias lineas"""
print(cadena1 + cadena2 + multilinea)
#cadenas y repeticion 
eco="ja"*3
print(eco)
#cambiar una cadena de minuscula a mayuscula
tu_nombre='Lucero'
print(tu_nombre.upper())
#cambiar una cadena de mayusculas a miniscula 
print(tu_nombre.lower())
#remplazar texto en una cadena
frase="me gusta programacion"
print(frase.replace("programacion","matematicas"))
#formato de concatenar cadenas (F-string)
edad=16
nombre='Lucero'
mensaje =f"hola, me llamo {nombre} y tengo\n{edad}años"
print(mensaje)
#contar los caracteres de una cadena 
texto= "¡felicidades por aun continuar en el CECY!!!"
cantidad_caracteres=len(texto)
print(cantidad_caracteres)
#comprobar si un texto contiene un palabra 
oracion="Aprender python es divertido"
if "java" in oracion:
    print("encontrado")
else:
 print("No esta")
 #validar contenido de una cadena 
 ncadena="al"
 print(ncadena.isalpha())#True
 print(ncadena.isalpha())#False
