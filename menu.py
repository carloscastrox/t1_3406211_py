# menu.py
# Creado por Carlos Andrés Castro Jaramillo
# Instalar por consola pip install colorama

# from colorama import init, Fore
#  print(Fore.RED + 'some red text')
#  print(Back.GREEN + 'and with a green background')
#  print(Style.DIM + 'and in dim text')
#  print(Style.RESET_ALL)
#  print('back to normal now')

import os #Interactúa con el sistema operativo (archivos, directorios, rutas, variables de entorno).
import sys #Maneja la configuración y el entorno del intérprete de Python (argumentos de línea de comandos, rutas de módulos).
import subprocess #Ejecuta comandos externos y programas, controlando sus entradas/salidas y errores.

while True: # infinito porque siempre es verdadero
    
    print("==========================================")
    print("Taller 1 Algoritmos Básicos en Python")
    print("Creado por Carlos Andrés Castro Jaramillo")
    print("MENÚ PRINCIPAL")
    print("==========================================\n")

    for i in range(1, 26):
        print(f"{i}. Ver Algoritmo {i}.py")
    print("0. Salir\n")

    opcion = input("Selecciona una opción: ")

    if opcion == "0":
        print("Saliendo...")
        break

    if opcion.isdigit() and 1 <= int(opcion) <= 25:
        archivo = f"a{opcion}.py"
        if os.path.exists(archivo):
            subprocess.run([sys.executable, archivo])
        else:
            print(f" No existe {archivo}")
    else:
        print("Opción inválida.")

    input("\nPresiona ENTER para continuar...")