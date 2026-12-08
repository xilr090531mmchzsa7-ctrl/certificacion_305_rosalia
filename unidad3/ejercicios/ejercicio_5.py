#Ejemplo con x crear un archivo nuevo, si el archivo
#ya existe se genera un error
try:
    with open("asistentes.txt","x", encoding="utf-8") as archivo:
        archivo.write("Hola queridos alumnos del 307\n")
        print("Es un placer programar con usted")
except FileExistsError:
    print("El archivo ya existe")