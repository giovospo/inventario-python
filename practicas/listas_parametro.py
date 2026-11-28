def contar_equipos(lista_equipos):

    return len(lista_equipos)


equipos = [

    {
        "host": "SERVIDOR-WEB"
    },

    {
        "host": "SERVIDOR-BD"
    },

    {
        "host": "KALI"
    }

]

cantidad = contar_equipos(
    equipos
)

print(
    "Cantidad de equipos:",
    cantidad
)

servidores = [

    {"host": "WEB"},

    {"host": "BD"}

]

print(
    contar_equipos(
        servidores
    )
)
