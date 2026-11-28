def generar_informe(lista_equipos):

    print(
        "Cantidad:",
        len(lista_equipos)
    )

    print()

    for equipo in lista_equipos:

        print("Host:", equipo["host"])

        print("IP:", equipo["ip"])

        print("-" * 30)


equipos = [

    {
        "host": "SERVIDOR-WEB",
        "ip": "192.168.1.10"
    },

    {
        "host": "SERVIDOR-BD",
        "ip": "192.168.1.20"
    }

]

generar_informe(equipos)
