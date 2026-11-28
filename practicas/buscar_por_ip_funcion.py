equipos = [

    {
        "usuario": "giovospo",
        "host": "PORTATIL-LENOVO-GIO",
        "ip": "172.28.141.247"
    },

    {
        "usuario": "admin",
        "host": "SERVIDOR-WEB",
        "ip": "192.168.1.10"
    },

    {
        "usuario": "postgres",
        "host": "SERVIDOR-BD",
        "ip": "192.168.1.20"
    }

]


def buscar_por_ip(ip_buscada):

    for equipo in equipos:

        if equipo["ip"] == ip_buscada:

            return equipo

    return None


ip_buscada = input(
    "Escriba una IP: "
)

resultado = buscar_por_ip(
    ip_buscada
)

if resultado:

    print(
        "Host:",
        resultado["host"]
    )

    print(
        "Usuario:",
        resultado["usuario"]
    )

else:

    print(
        "IP no encontrada"
    )
