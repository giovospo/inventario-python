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

busqueda = input(
    "Escriba un host: "
)

encontrado = False

for equipo in equipos:

    if equipo["host"] == busqueda:

        encontrado = True

        print()

        print("Equipo encontrado")

        print(
            "Usuario:",
            equipo["usuario"]
        )

        print(
            "IP:",
            equipo["ip"]
        )

if not encontrado:

    print(
        "Equipo no encontrado"
    )
