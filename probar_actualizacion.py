from database.equipos_db import (
    actualizar_ip,
    buscar_equipo
)

actualizar_ip(
    "PC-001",
    "192.168.1.100"
)

print(
    buscar_equipo("PC-001")
)
