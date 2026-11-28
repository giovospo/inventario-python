equipos = [

    {
        "host": "WEB",
        "ip": "192.168.1.10",
        "usuario": "admin"
    },

    {
        "host": "BD",
        "ip": "192.168.1.20",
        "usuario": "postgres"
    },

    {
        "host": "KALI",
        "ip": "172.28.141.247",
        "usuario": "giovospo"
    }

]


def buscar_por_host(lista, host):

    for equipo in lista:

        if equipo["host"] == host:

            return equipo

    return None


def buscar_por_ip(lista, ip):

    for equipo in lista:

        if equipo["ip"] == ip:

            return equipo

    return None


print("1. Buscar por host")
print("2. Buscar por IP")

opcion = input("Opción: ")

if opcion == "1":

    host = input("Host: ")

    resultado = buscar_por_host(
        equipos,
        host
    )

elif opcion == "2":

    ip = input("IP: ")

    resultado = buscar_por_ip(
        equipos,
        ip
    )

if resultado:

    print()

    print(
        "Host:",
        resultado["host"]
    )

    print(
        "IP:",
        resultado["ip"]
    )

    print(
        "Usuario:",
        resultado["usuario"]
    )

else:

    print(
        "No encontrado"
    )
