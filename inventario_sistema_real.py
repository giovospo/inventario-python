from sistema import (
    obtener_usuario,
    obtener_host,
    obtener_ip,
    obtener_fecha
)

equipo = {
    "usuario": obtener_usuario(),
    "host": obtener_host(),
    "ip": obtener_ip(),
    "fecha": obtener_fecha()
}

with open("inventario_real.txt", "w") as archivo:

    for clave, valor in equipo.items():

        archivo.write(
            f"{clave}: {valor}\n"
        )

print("Inventario creado")
