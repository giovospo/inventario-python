def buscar_por_ip(lista_equipos, ip_buscada):

    for equipo in lista_equipos:

        if equipo["ip"] == ip_buscada:

            return equipo

    return None


servidores = [

    {
        "host": "WEB",
        "ip": "192.168.1.10"
    },

    {
        "host": "BD",
        "ip": "192.168.1.20"
    }

]


resultado = buscar_por_ip(
    servidores,
    "192.168.1.20"
)

if resultado:

    print(
        "Host:",
        resultado["host"]
    )

    print(
        "IP:",
        resultado["ip"]
    )

else:

    print(
        "No encontrado"
    )
