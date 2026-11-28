equipos = [

    {
        "host": "WEB",
        "ip": "192.168.1.10",
        "usuario": "admin"
    },

    {
        "host": "BD",
        "ip": "192.168.1.20",
        "usuario": "postgres"
    },

    {
        "host": "KALI",
        "ip": "172.28.141.247",
        "usuario": "giovospo"
    }

]


def buscar_por_host(lista_equipos, host_buscado):

    for equipo in lista_equipos:

        if equipo["host"] == host_buscado:

            return equipo

    return None

host_buscado = input(
    "Escriba un host: "
)

resultado = buscar_por_host(
    equipos,
    host_buscado
)

if resultado:

    print()

    print(
        "Host:",
        resultado["host"]
    )

    print(
        "IP:",
        resultado["ip"]
    )

    print(
        "Usuario:",
        resultado["usuario"]
    )

else:

    print(
        "Host no encontrado"
    )
