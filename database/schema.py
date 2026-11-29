from database.conexion import get_connection


def create_database():

    conn = get_connection()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS equipos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        usuario TEXT,
        ip TEXT,
        sistema_operativo TEXT,
        ubicacion TEXT
    )
    """)

    conn.commit()
    conn.close()

    print("Base de datos creada correctamente")


if __name__ == "__main__":
    create_database()
