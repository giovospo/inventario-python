equipos = [

    {
        "nombre": "Servidor Web",
        "ip": "192.168.1.10"
    },

    {
        "nombre": "Servidor BD",
        "ip": "192.168.1.20"
    },

    {
        "nombre": "Kali",
        "ip": "172.28.141.247"
    }

]

with open("equipos.txt", "w") as archivo:

    for equipo in equipos:

        archivo.write(
            f"Nombre: {equipo['nombre']}\n"
        )

        archivo.write(
            f"IP: {equipo['ip']}\n\n"
        )

print("Inventario guardado")
