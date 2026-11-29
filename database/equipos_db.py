from database.conexion import get_connection


def agregar_equipo(
    nombre,
    usuario,
    ip,
    sistema_operativo,
    ubicacion
):

    conn = get_connection()

    conn.execute(
        """
        INSERT INTO equipos(
            nombre,
            usuario,
            ip,
            sistema_operativo,
            ubicacion
        )
        VALUES (?,?,?,?,?)
        """,
        (
            nombre,
            usuario,
            ip,
            sistema_operativo,
            ubicacion
        )
    )

    conn.commit()
    conn.close()

def listar_equipos():

    conn = get_connection()

    cursor = conn.execute(
        """
        SELECT *
        FROM equipos
        """
    )

    equipos = cursor.fetchall()

    conn.close()

    return equipos


def buscar_equipo(nombre):

    conn = get_connection()

    cursor = conn.execute(
        """
        SELECT *
        FROM equipos
        WHERE nombre = ?
        """,
        (nombre,)
    )

    equipo = cursor.fetchone()

    conn.close()

    return equipo

def actualizar_ip(
    nombre,
    nueva_ip
):

    conn = get_connection()

    conn.execute(
        """
        UPDATE equipos
        SET ip = ?
        WHERE nombre = ?
        """,
        (
            nueva_ip,
            nombre
        )
    )

    conn.commit()
    conn.close()

def eliminar_equipo(nombre):

    conn = get_connection()

    conn.execute(
        """
        DELETE FROM equipos
        WHERE nombre = ?
        """,
        (nombre,)
    )

    conn.commit()
    conn.close()

def actualizar_equipo(
    nombre,
    usuario,
    ip,
    sistema_operativo,
    ubicacion
):

    conn = get_connection()

    conn.execute(
        """
        UPDATE equipos
        SET usuario = ?,
            ip = ?,
            sistema_operativo = ?,
            ubicacion = ?
        WHERE nombre = ?
        """,
        (
            usuario,
            ip,
            sistema_operativo,
            ubicacion,
            nombre
        )
    )

    conn.commit()
    conn.close()
