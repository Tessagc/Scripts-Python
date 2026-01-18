# manipulacion carpetas
import os
import shutil
import zipfile
from  pathlib import Path


# menu opciones
def menu():
    print("\n**************************************************")
    print("     1. Cambiar directorio de trabajo actual")
    print("     2. Crear una carpeta nueva")
    print("     3. Crear un archivo nuevo")
    print("     4. Comprobar si es un archivo o directorio")
    print("     5. Ver arbol del directorio actual")
    print("     6. Leer contenido del archivo")
    print("     7. Añadir contenido al archivo")
    print("     8. Eliminar carpeta")
    print("     9. Eliminar archivo")
    print("     10. Comprimir contenido carpeta")
    print("     -1. Salir del programa")
    print("**************************************************")
    print("Directorio de trabajo actual: " + os.getcwd())
    print("\nSelecciona una opcion: ")


# cambiar directorio
def cambiarDirectorio(cambio):

    if os.path.exists(cambio):
        os.chdir(cambio)
        return cambio
    else:
        print("Esta carpeta no existe")
        return os.getcwd()

# crear una nueva carpeta
def crearCarpeta():
    nombre = input("Nombre de la carpeta nueva que se va a crear: ")
    if os.path.exists(Path(os.getcwd(),nombre)):
        print("Esta carpeta ya existe")
    else:
        os.makedirs(Path(os.getcwd(),nombre))
        print(f'Carpeta creada: {Path(os.getcwd(),nombre)}')

# comprobar si es un archivo o un directorio
def comprobacion():
    ruta = Path(os.getcwd())
    for objeto in Path(ruta).glob('*'):
        archi = os.path.basename(objeto)
        if os.path.isfile(objeto):
            print(f'{archi} es un archivo')
        elif os.path.isdir(objeto):
            print(f'{archi} es un directorio')

# crear un nuevo archivo
def crearArchivo():
    nombre = input("Nombre del archivo nuevo que se va a crear: ").lower()
    extension = input("Escribe la extension del archivo que quieres crear: ")
    contenido = input("Escribe el contenido del nuevo archivo: ")
    completo = nombre +'.' + extension

    if os.path.exists(Path(os.getcwd(),completo)):
        print("Este archivo ya existe")
    else:
        nuevo = open(completo,'w')
        nuevo.write(contenido)
        nuevo = open(completo,'r')
        print(f'Archivo creado: {Path(os.getcwd(),completo)}')
        print(f'Contenido del archivo: {nuevo.read()}')



# leer contenido de un archivo
def numArchivo():
    ruta_Actual = Path(os.getcwd())
    lista_archivos = []
    contador = 1
    for archivo in ruta_Actual.glob('*.*'):
        lista_archivos.append(archivo)
        contador+=1
    return lista_archivos

def mostrarArchivo(lista):
    contador = 1
    for arch in lista:
        print(f'{contador}: {arch}')
        contador+= 1

    eleccion = input("Selecciona el archivo que quieres leer: ")
    archivo_Elegido = Path.read_text(lista[int(eleccion)  - 1])
    print(archivo_Elegido)

# añadir contenido a un archivo
def añadirContenido(lista):
    contador = 1
    for arch in lista:
        print(f'{contador}: {arch}')
        contador += 1

    eleccion = input("Selecciona el archivo que quieres modificar: ")
    archivo = open(lista[int(eleccion) - 1],'a')
    contenido = "\n" + input("Contenido que se añadira al nuevo archivo: ")
    archivo.write(contenido)
    archivo.close()
    archivo = open(lista[int(eleccion) - 1],'r')
    print("Contenido del archivo actualizado:")
    print(archivo.read())


# eliminar carpeta
def eliminarCarpeta():
    arbolActual()
    nombre = input("Nombre de la carpeta que quieres eliminar: ")
    if not os.path.exists(Path(os.getcwd(),nombre)):
        print("Esta carpeta no existe")
    else:
        for archivo in Path(os.getcwd(),nombre).glob('*.*'):
            os.remove(archivo)
        Path.rmdir(Path(os.getcwd(),nombre))

# eliminar archivo
def eliminarArchivo(lista):
    contador = 1
    for arch in lista:
        print(f'{contador}: {arch}')
        contador += 1

    eleccion = input("Selecciona el archivo que quieres modificar: ")
    nombre = lista[int(eleccion) - 1]
    if not os.path.exists(nombre):
        print("El archivo no existe")
    else:
        os.remove(nombre)

# comprimir contenido carpeta
def comprimirCarpeta():
    arbolActual()
    comprimido = "Comprimido"
    carpeta = input("Nombre de la carpeta cuyo contenido se va a comprimir: ")
    shutil.make_archive(comprimido,'zip',carpeta)


# arbol del directorio actual
def arbolActual():
    print("Arbol del directorio de trabajo actual: ")
    for raiz, dir, archivos in os.walk(os.getcwd()):
        nivel = raiz.replace(os.getcwd(), '').count(os.sep)  # suma 1 por cada \ de separacion
        sangria = '|    ' * nivel  # una sangria por cada nivel
        nombreDirec = os.path.basename(raiz)  # nombre base del directorio
        print(f'{sangria}|dir|- {nombreDirec}')
        for archivo in archivos:
            print(f'{sangria}|    |- {archivo}')


# main
eleccion = 0

while eleccion != '-1':
    menu()
    eleccion = input("Elige una de las opciones: ")
    if str(eleccion) == '1':
        cambio = input("Dime la ruta del directorio al que quieres cambiar: ")
        os.chdir(cambiarDirectorio(cambio))
    elif str(eleccion) == '2':
        crearCarpeta()
    elif str(eleccion) == '3':
        crearArchivo()
    elif str(eleccion) == '4':
        comprobacion()
    elif str(eleccion) == '5':
        arbolActual()
    elif str(eleccion) == '6':
        lista_archivos = numArchivo()
        mostrarArchivo(lista_archivos)
    elif str(eleccion) == '7':
        lista_archivos = numArchivo()
        añadirContenido(lista_archivos)
    elif str(eleccion) == '8':
        eliminarCarpeta()
    elif str(eleccion) == '9':
        lista_archivos = numArchivo()
        eliminarArchivo(lista_archivos)
    elif str(eleccion) == '10':
        comprimirCarpeta()
    elif str(eleccion) == '-1':
        print("Saliendo del programa...")
    else:
        print("Opcion no valida")




