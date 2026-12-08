"""Eliminar un borrado y avisar si el chirvo no exixste """
import os #perimite eliminar un archivo con os.remove
try:
    #buscar el archivo en la carpeta de trabajo e intentar eliminarlo
    os.remove("grupo_nuevo.txt")
except FileExistsError:
   #si python no encuentra el archivo, muestra este aviso
   print("El archivo ya no existe")