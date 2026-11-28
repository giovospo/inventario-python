with open(
    "equipos_guardados.txt",
    "r"
) as archivo:

    for linea in archivo:

        datos = linea.strip().split(",")

        host = datos[0]

        ip = datos[1]

        usuario = datos[2]

        print("Host:", host)

        print("IP:", ip)

        print("Usuario:", usuario)

        print("-" * 30)
