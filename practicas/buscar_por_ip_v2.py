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
    }

]


def buscar_por_ip(lista_equipos, ip_buscada):

    for equipo in lista_equipos:

        if equipo["ip"] == ip_buscada:

            return equipo

    return None


resultado = buscar_por_ip(
    equipos,
    "192.168.1.10"
)

print(resultado)
