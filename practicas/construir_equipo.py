def construir_equipo(usuario, host, ip):

    return {
        "usuario": usuario,
        "host": host,
        "ip": ip
    }


equipo = construir_equipo(
    "giovospo",
    "PORTATIL-LENOVO-GIO",
    "172.28.141.247"
)

print("Usuario:", equipo["usuario"])

print("Host:", equipo["host"])

print("IP:", equipo["ip"])
