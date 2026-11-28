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


ip = input(
    "Escriba una IP: "
)

resultado = buscar_por_ip(
    servidores,
    ip
)

if resultado:

    print(
        "Host:",
        resultado["host"]
    )

else:

    print(
        "No encontrado"
    )
