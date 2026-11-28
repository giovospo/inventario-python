while True:

    try:

        numero = int(
            input("Escriba un número: ")
        )

        print(
            "Correcto:",
            numero
        )

        break

    except ValueError:

        print(
            "Debe escribir un número"
        )
