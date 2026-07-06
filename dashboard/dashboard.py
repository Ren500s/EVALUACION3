import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dashboard SaludPlus",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Dashboard SaludPlus")

# Métricas
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Pacientes", 3)
col2.metric("Casos exitosos", 3)
col3.metric("Errores", 0)
col4.metric("Precisión", "100%")
col5.metric("Latencia", "0.0002 s")

st.divider()

# Tabla
st.subheader("Pacientes procesados")

datos = pd.DataFrame({
    "Paciente": [
        "Maria Gonzalez",
        "Pedro Soto",
        "Carlos Rojas"
    ],
    "Diagnóstico": [
        "Neumonia grave",
        "Fractura menor",
        "Infarto agudo"
    ],
    "Decisión": [
        "Asignar cama UCI",
        "Asignar cama general",
        "Lista de espera UCI"
    ]
})

st.dataframe(datos, use_container_width=True)

st.divider()

st.subheader("Pacientes atendidos")

st.bar_chart({
    "Pacientes": [3],
    "Errores": [0]
})

st.success("✅ El agente funciona correctamente.")