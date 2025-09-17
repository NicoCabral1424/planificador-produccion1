import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta

st.set_page_config(page_title="Planificador de Producción", layout="centered")

st.title("🛠️ Planificador de Producción - Diagrama de Gantt")

st.markdown("Agregá tus tareas de producción para generar un diagrama de Gantt automáticamente.")

# Crear formulario para ingresar datos
with st.form("form_tareas"):
    tarea = st.text_input("Nombre de la tarea")
    fecha_inicio = st.date_input("Fecha de inicio", value=datetime.today())
    duracion = st.number_input("Duración (en días)", min_value=1, step=1)
    agregar = st.form_submit_button("Agregar tarea")

# Inicializar sesión para almacenar las tareas
if "tareas" not in st.session_state:
    st.session_state.tareas = []

# Agregar tarea al estado
if agregar and tarea:
    fecha_fin = fecha_inicio + timedelta(days=duracion)
    st.session_state.tareas.append({
        "Tarea": tarea,
        "Inicio": fecha_inicio,
        "Fin": fecha_fin,
        "Duración (días)": duracion
    })

# Mostrar tabla de tareas
if st.session_state.tareas:
    st.subheader("📋 Tareas ingresadas")
    df = pd.DataFrame(st.session_state.tareas)
    st.dataframe(df)

    # Crear diagrama de Gantt con Plotly
    st.subheader("📊 Diagrama de Gantt")
    fig = px.timeline(
        df,
        x_start="Inicio",
        x_end="Fin",
        y="Tarea",
        title="Diagrama de Gantt de Producción",
        color="Tarea"
    )
    fig.update_yaxes(autorange="reversed")
    st.plotly_chart(fig, use_container_width=True)

# Botón para reiniciar
if st.button("🔄 Reiniciar planificación"):
    st.session_state.tareas = []
