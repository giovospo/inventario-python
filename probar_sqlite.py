from database.equipos_db import (
    agregar_equipo,
    listar_equipos
)

agregar_equipo(
    "PC-002",
    "Mafe",
    "192.168.1.20",
    "Windows 10",
    "Bogotá"
)

print("Equipos registrados:\n")

for equipo in listar_equipos():
    print(equipo)
