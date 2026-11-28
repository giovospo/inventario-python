from inventario import *

equipos = cargar_equipos()

mostrar_todos(
    equipos
)

actualizar_equipo(
    equipos
)

print()

print("DESPUÉS:")

mostrar_todos(
    equipos
)
