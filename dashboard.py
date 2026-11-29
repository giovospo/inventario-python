import sqlite3
import pandas as pd
import streamlit as st

from database.equipos_db import (
    agregar_equipo,
    buscar_equipo,
    eliminar_equipo
)

st.set_page_config(
    page_title="Inventario TI",
    page_icon="💻",
    layout="wide"
)

st.title("💻 Inventario de Equipos TI")

with st.expander("➕ Registrar nuevo equipo"):

    nombre = st.text_input("Nombre")

    usuario = st.text_input("Usuario")

    ip = st.text_input("IP")

    sistema = st.text_input(
        "Sistema operativo"
    )

    ubicacion = st.text_input(
        "Ubicación"
    )

    if st.button("Guardar equipo"):

        equipo_existente = buscar_equipo(
            nombre
        )

        if equipo_existente:

            st.warning(
                "⚠️ Ese equipo ya existe"
            )

        else:

            agregar_equipo(
                nombre,
                usuario,
                ip,
                sistema,
                ubicacion
            )

            st.success(
                "✅ Equipo registrado correctamente"
            )

conn = sqlite3.connect(
    "database/inventario.db"
)

query = """
SELECT *
FROM equipos
"""

df = pd.read_sql_query(
    query,
    conn
)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Equipos",
        len(df)
    )

with col2:
    st.metric(
        "Usuarios únicos",
        df["usuario"].nunique()
    )

filtro = st.text_input(
    "🔎 Buscar equipo"
)

if filtro:

    df = df[
        df["nombre"]
        .str.contains(
            filtro,
            case=False,
            na=False
        )
    ]

st.subheader(
    "Equipos registrados"
)

st.dataframe(
    df,
    width="stretch"
)

st.subheader(
    "🗑️ Eliminar equipo"
)

equipo_eliminar = st.selectbox(
    "Selecciona un equipo",
    df["nombre"].tolist()
)

if st.button(
    "Eliminar equipo"
):

    eliminar_equipo(
        equipo_eliminar
    )

    st.success(
        "✅ Equipo eliminado correctamente"
    )

    st.rerun()

conn.close()
