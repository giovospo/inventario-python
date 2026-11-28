from sistema import (
    obtener_usuario,
    obtener_host,
    obtener_ip,
    obtener_fecha,
    obtener_memoria
)


def generar_informe():

    fecha = obtener_fecha()

    nombre_archivo = (
        f"informes/informe_{fecha.strftime('%Y%m%d_%H%M%S')}.txt"
    )

    with open(nombre_archivo, "w") as archivo:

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

    return nombre_archivo
