import os

archivos = os.listdir(
    "informes"
)

archivos.sort()

ultimo = archivos[-1]

print(
    "Último informe:"
)

print(ultimo)

print()

with open(
    f"informes/{ultimo}",
    "r"
) as archivo:

    print(
        archivo.read()
    )
