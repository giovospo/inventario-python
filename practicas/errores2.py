try:

    edad = int(
        input("¿Qué edad tienes? ")
    )

    print("Edad:", edad)

except ValueError:

    print(
        "Error: debes escribir un número"
    )
