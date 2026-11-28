equipo = {

    "host": "CORREO",

    "ip": "192.168.1.50",

    "usuario": "mailadmin"
}

with open(
    "equipos_guardados.txt",
    "a"
) as archivo:

    archivo.write(
        f"{equipo['host']},"
        f"{equipo['ip']},"
        f"{equipo['usuario']}\n"
    )

print(
    "Equipo guardado"
)
