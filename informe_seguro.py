import os

try:

    archivos = os.listdir(
        "informes"
    )

    archivos.sort()

    ultimo = archivos[-1]

    print(
        "Último informe:"
    )

    print(ultimo)

except IndexError:

    print(
        "No existen informes"
    )
