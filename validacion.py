while True:

    opcion = input(
        "Escriba un número entre 1 y 5: "
    )

    if opcion in [
        "1",
        "2",
        "3",
        "4",
        "5"
    ]:

        print("Opción válida")
        break

    else:

        print("Opción incorrecta")
