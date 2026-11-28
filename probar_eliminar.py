from inventario import *

equipos = cargar_equipos()

mostrar_todos(
    equipos
)

eliminar_equipo(
    equipos
)

print()

print("Después:")

mostrar_todos(
    equipos
)
