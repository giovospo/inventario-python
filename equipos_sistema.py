from sistema import (
    obtener_usuario,
    obtener_host,
    obtener_ip
)

equipos = [

    {
        "usuario": obtener_usuario(),

        "host": obtener_host(),

        "ip": obtener_ip()
    }

]

for equipo in equipos:

    print("Usuario:", equipo["usuario"])

    print("Host:", equipo["host"])

    print("IP:", equipo["ip"])
