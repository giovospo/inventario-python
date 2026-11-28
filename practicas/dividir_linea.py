with open(
    "equipos_guardados.txt",
    "r"
) as archivo:

    for linea in archivo:

        datos = linea.strip().split(",")

        print(datos)
