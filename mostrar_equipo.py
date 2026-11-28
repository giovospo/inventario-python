def mostrar_equipo(equipo):

    if equipo:

        print()

        print(
            "Host:",
            equipo["host"]
        )

        print(
            "IP:",
            equipo["ip"]
        )

        print(
            "Usuario:",
            equipo["usuario"]
        )

    else:

        print(
            "Equipo no encontrado"
        )

equipo = {

    "host": "KALI",

    "ip": "172.28.141.247",

    "usuario": "giovospo"
}

mostrar_equipo(
    equipo
)
