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
def listar_equipos(lista):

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

    try:

        octetos = ip.split(".")

        if len(octetos) != 4:

            raise ValueError

        for octeto in octetos:

            numero = int(octeto)

            if numero < 0 or numero > 255:

                raise ValueError

    except ValueError:

        print()

        print(
            "IP no válida"
        )

        return

    for equipo in lista:

        if equipo["host"] == host:

            print()

            print(
                "Host ya existe"
            )

            return

    for equipo in lista:

        if equipo["ip"] == ip:

            print()

            print(
                "IP ya existe"
            )

            return

    equipo = {

        "host": host,

        "ip": ip,

        "usuario": usuario
    }

    lista.append(
        equipo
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
def mostrar_todos(lista):

    for equipo in lista:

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

        print(
            "-" * 30
        )

def eliminar_equipo(lista):

    host = input(
        "Host a eliminar: "
    )

    for equipo in lista:

        if equipo["host"] == host:

            lista.remove(
                equipo
            )

            guardar_todos_los_equipos(
                lista
            )

            print()

            print(
                "Equipo eliminado"
            )

            return

    print()

    print(
        "Equipo no encontrado"
    )

def guardar_todos_los_equipos(lista):

    with open(
        "equipos_guardados.txt",
        "w"
    ) as archivo:

        for equipo in lista:

            archivo.write(
                f"{equipo['host']},"
                f"{equipo['ip']},"
                f"{equipo['usuario']}\n"
            )
def actualizar_equipo(lista):

    host = input(
        "Host a actualizar: "
    )

    for equipo in lista:

        if equipo["host"] == host:

            print()

            nueva_ip = input(
                "Nueva IP: "
            )

            nuevo_usuario = input(
                "Nuevo usuario: "
            )

            equipo["ip"] = nueva_ip

            equipo["usuario"] = nuevo_usuario

            guardar_todos_los_equipos(
                lista
            )

            print()

            print(
                "Equipo actualizado"
            )

            return

    print()

    print(
        "Equipo no encontrado"
    )
