import os
import subprocess
from datetime import datetime


def obtener_usuario():
    return os.getenv("USER")


def obtener_host():
    return subprocess.run(
        ["hostname"],
        capture_output=True,
        text=True
    ).stdout.strip()


def obtener_ip():
    return subprocess.run(
        ["hostname", "-I"],
        capture_output=True,
        text=True
    ).stdout.strip()


def obtener_fecha():
    return datetime.now()


def obtener_memoria():
    return subprocess.run(
        ["free", "-h"],
        capture_output=True,
        text=True
    ).stdout


def generar_informe():

    fecha = obtener_fecha()

    nombre_archivo = (
        f"informes/informe_{fecha.strftime('%Y%m%d_%H%M%S')}.txt"
    )

    with open(nombre_archivo, "w") as archivo:

        archivo.write("===== INFORME =====\n")

        archivo.write(
            f"Usuario: {obtener_usuario()}\n"
        )

        archivo.write(
            f"Host: {obtener_host()}\n"
        )

        archivo.write(
            f"IP: {obtener_ip()}\n"
        )

        archivo.write(
            f"Fecha: {fecha}\n"
        )

        archivo.write("\nMEMORIA\n")

        archivo.write(
            obtener_memoria()
        )

    print("Informe creado:")
    print(nombre_archivo)


while True:

    print("\n===== CENTRO DE CONTROL V3 =====")

    print("1. Usuario")
    print("2. Host")
    print("3. IP")
    print("4. Fecha")
    print("5. Memoria")
    print("6. Generar informe")
    print("7. Salir")

    opcion = input("\nSeleccione una opción: ")

    if opcion == "1":

        print("Usuario:", obtener_usuario())

    elif opcion == "2":

        print("Host:", obtener_host())

    elif opcion == "3":

        print("IP:", obtener_ip())

    elif opcion == "4":

        print("Fecha:", obtener_fecha())

    elif opcion == "5":

        print(obtener_memoria())

    elif opcion == "6":

        generar_informe()

    elif opcion == "7":

        print("Hasta luego")
        break

    else:

        print("Opción inválida")
