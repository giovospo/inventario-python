from sistema import (
    obtener_usuario,
    obtener_host,
    obtener_ip
)

def obtener_equipo():

    return {
        "usuario": obtener_usuario(),
        "host": obtener_host(),
        "ip": obtener_ip()
    }

equipo = obtener_equipo()

print("Usuario:", equipo["usuario"])

print("Host:", equipo["host"])

print("IP:", equipo["ip"])
