# SISTEMA DE REGISTRO DE ESTUDIANTES Y CALIFICACIONES
# Importamos las herranientas necesarias
import json
import os

# Configuracion del sistema
ARCHIVO = "estudiantes . json"
NOTA_MINIMA = 7.0

# Funcion para cargar los estudiantes

def cargar_estudiantes ():
    if os.path.exists (ARCHIVO):
        try :
            with open (ARCHIVO, "r" , enconding= "utf - 8") as archivo:
                return json.load (archivo)
        except (json.JSONecodeError, OSError):
            print ("Aviso: no se pudo leer el archivo.")
            return []

# Funcion para guardar los estudiantes

def guardar_estudiante (estudiantes):
    with open (ARCHIVO, "w", enconding= "utf - 8") as archivo:
        json.dump (estudiantes, archivo, indent=4, ensure_ascii=False)

# Funcion para registrar estudiantes

def registrar_estudiante(estudiantes):    
    nombre = input ("Ingrese el nombre del estudiante: ")

    calificaciones = []

    for i in range(3):
        while True:
            try :
                nota = float(input("Ingrese la calificacion {i+1}:")) 
                if 0 <= nota <= 10:
                    calificaciones.append(nota)
                    break
                else:
                    print("La nota debe estar entre 0 y 10")
            except ValueError:
                print("ingrese un nuemro valido")

                estudiante = {"nombre": nombre, "calificaciones": calificaciones}

                estudiantes.append(estudiante)
                guardar_estudiante(estudiantes)

                print("Estudiante registrado correctamente.")

# Funcion para mostrar estudiantes

def mostrar_estudiantes(estudiantes):
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return

    for estudiante in estudiantes:
        promedio = sum(estudiante["calificaciones"]) / len(estudiante["calificaciones"])

        print("\nNombre:",estudiante["nombre"])
        print("Calificaciones:", estudiante["calificaciones"])
        print("Promedio:",round(promedio, 2))

        if promedio >= NOTA_MINIMA:
            print("Estado:APROBADO")
        else:
            print("Estado:REPROBADO")

# Funcion para buscar estudiante

def buscar_estudiante(estudiantes):
    nombre = input("Ingrese el nombre que desea buscar: ")

    encontrado = False

    for estudiante in estudiantes:
        if nombre.lower()in estudiantes["nombre"].lower():
            print("Estudiante encontrado:", estudiante["nombre"])
            encontrado = True

            if not encontrado:
                print("No se encontro el estudiante.")

# Menu principal

def menu():
    estudiantes = cargar_estudiantes()

    while True: 
        print("\n===== ISTEMA DE ESTUDIANTES =====")
        print("1.Registrar estudiantes")
        print("2.Mostrar estudiantes")
        print("3.Buscar estudiante")
        print("4.Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1": registrar_estudiante(estudiantes)

        elif opcion == "2": mostrar_estudiantes(estudiantes)

        elif opcion == "3": buscar_estudiante(estudiantes)

        elif opcion == "4": 
            print("Gracias por utilizar el sistema.")
            break

        else:
            print("Opcion incorrecta. Intente nuevamente.")

if __name__ == "__main__" :
    menu() 
            



                    
                    

        







     