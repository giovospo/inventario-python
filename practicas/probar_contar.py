from inventario import *

equipos = cargar_equipos()

print(
    "Cantidad:",
    contar_equipos(
        equipos
    )
)
