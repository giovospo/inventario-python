def construir_equipo(usuario, host, ip):

    return {
        "usuario": usuario,
        "host": host,
        "ip": ip
    }


equipos = [

    construir_equipo(
        "giovospo",
        "PORTATIL-LENOVO-GIO",
        "172.28.141.247"
    ),

    construir_equipo(
        "admin",
        "SERVIDOR-WEB",
        "192.168.1.10"
    ),

    construir_equipo(
        "postgres",
        "SERVIDOR-BD",
        "192.168.1.20"
    )

]


for equipo in equipos:

    print("Usuario:", equipo["usuario"])

    print("Host:", equipo["host"])

    print("IP:", equipo["ip"])

    print("-" * 30)

    print()

    print(
          "Cantidad de equipos:",
    len(equipos)
    )
