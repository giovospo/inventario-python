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

    print("Informe creado:")

    print(nombre_archivo)

generar_informe()
