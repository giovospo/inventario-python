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

ip_buscada = input(
    "Escriba una IP: "
)

encontrado = False

for equipo in equipos:

    if equipo["ip"] == ip_buscada:

        encontrado = True

        print()

        print("Equipo encontrado")

        print(
            "Host:",
            equipo["host"]
        )

        print(
            "Usuario:",
            equipo["usuario"]
        )

if not encontrado:

    print(
        "IP no encontrada"
    )
