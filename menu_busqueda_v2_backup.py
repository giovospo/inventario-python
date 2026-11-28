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


def mostrar_equipo(equipo):

    if equipo:

        print()

        print("Host:", equipo["host"])

        print("IP:", equipo["ip"])

        print("Usuario:", equipo["usuario"])

    else:

        print()

        print("Equipo no encontrado")


def listar_equipos(lista):

    print()

    for equipo in lista:

        print(
            equipo["host"]
        )


def contar_equipos(lista):

    return len(lista)


def agregar_equipo(lista):

    host = input(
        "Nuevo host: "
    )

    ip = input(
        "Nueva IP: "
    )

    usuario = input(
        "Usuario: "
    )

    lista.append(
        {
            "host": host,
            "ip": ip,
            "usuario": usuario
        }
    )

    with open(
        "equipos_guardados.txt",
        "a"
    ) as archivo:

        archivo.write(
            f"{host},{ip},{usuario}\n"
        )
    print()

    print(
        "Equipo añadido correctamente"
    )

while True:

    print("\n=== MENÚ ===")

    print("1. Buscar por host")
    print("2. Buscar por IP")
    print("3. Listar equipos")
    print("4. Contar equipos")
    print("5. Añadir equipo")
    print("6. Salir")

    opcion = input(
        "Seleccione una opción: "
    )

    if opcion == "1":

        host = input(
            "Host: "
        )

        resultado = buscar_por_host(
            equipos,
            host
        )

        mostrar_equipo(
            resultado
        )

    elif opcion == "2":

        ip = input(
            "IP: "
        )

        resultado = buscar_por_ip(
            equipos,
            ip
        )

        mostrar_equipo(
            resultado
        )

    elif opcion == "3":

        listar_equipos(
            equipos
        )

    elif opcion == "4":

        print()

        print(
            "Cantidad de equipos:",
            contar_equipos(
                equipos
            )
        )


    elif opcion == "5":

        agregar_equipo(
            equipos
        )

    elif opcion == "6":

        print()

        print(
            "Hasta luego"
        )

        break

    else:

        print()

        print(
            "Opción inválida"
        )
