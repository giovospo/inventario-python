from inventario import *

equipos = cargar_equipos()

agregar_equipo(
    equipos
)

print()

print(
    "Cantidad:",
    contar_equipos(
        equipos
    )
)
