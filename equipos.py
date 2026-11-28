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

for equipo in equipos:

    print("Nombre:", equipo["nombre"])

    print("IP:", equipo["ip"])

    print()
