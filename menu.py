from reportes import generar_informe
from sistema import (
    obtener_usuario,
    obtener_host,
    obtener_ip,
    obtener_fecha,
    obtener_memoria
)

print("Usuario:", obtener_usuario())

print("Host:", obtener_host())

print("IP:", obtener_ip())

print("Fecha:", obtener_fecha())

print(obtener_memoria())

print()
print("Generando informe...")

nombre = generar_informe()

print("Informe creado:")
print(nombre)
