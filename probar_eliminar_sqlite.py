from database.equipos_db import (
    eliminar_equipo,
    listar_equipos
)

eliminar_equipo("PC-002")

print("Equipos después de eliminar:\n")

for equipo in listar_equipos():
    print(equipo)
