def cargar_equipos():

    equipos = []

    with open(
        "equipos_guardados.txt",
        "r"
    ) as archivo:

        for linea in archivo:

            datos = linea.strip().split(",")

            equipo = {

                "host": datos[0],

                "ip": datos[1],

                "usuario": datos[2]
            }

            equipos.append(
                equipo
            )

    return equipos


equipos = cargar_equipos()

for equipo in equipos:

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

    print("-" * 30)
