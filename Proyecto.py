# Bibliotecas
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import linregress
import streamlit as st

# Configuracion inical
st.set_page_config(page_title = "Proyecto de operaciones unitarias")
st.title("Proyecto de operaciones unitarias")
st.write("Hola")

# Historiales
if "ListadeOperaciones" not in st.session_state:
    st.session_state.ListadeOperaciones = ["Filtración","Extracción","Separación","Liofilización","Evaporación"]
# Filtración
if "TipodeFiltración" not in st.session_state:
    st.session_state.TipodeFiltración = ["Presión Constante","Velocidad Constante"]
if "HistorialdeFiltración" not in st.session_state:
    st.session_state.HistorialdeFiltración = []

# Menu
st.sidebar.header("Tipo de operación")
operacion_base=st.sidebar.selectbox("Selecciona la operación",st.session_state.ListadeOperaciones)
if operacion_base == "Filtración":
    filtracion_base = st.sidebar.selectbox("Selecciona el tipo de filtración", st.session_state.TipodeFiltración)
    if filtracion_base == "Presión Constante":
        st.info(f"Modulo de {operacion_base} {filtracion_base} seleccionado")
        st.sidebar.header("Ingresa los datos")
        presion_psi = st.sidebar.number_input("Presión de operación (psi)", value=15.0, format="%.2f")
        input_tiempo = st.sidebar.text_area("Tiempos (s) (separados por espacios)", "0 30 60 90 120 150")
        input_peso = st.sidebar.text_area("Peso (kg) (separados por espacios)", "0 0.30 0.50 0.65 0.77 0.87")
        Area = st.sidebar.number_input("Área de filtración (m^3)", value = 0.050000, format="%.6f", step=0.01)
        Densidad = st.sidebar.number_input("Densidad (kg/m^3)", value = 1000.00, format="%.2f")
        Viscosidad = st.sidebar.number_input("Viscosidad del fluido (Pa*s)", value = 0.001000, format ="%.6f")
        Masa_seca = st.sidebar.number_input("Masa de filtrado seco (g)", value=50.00, format="%.4f")
        Masa_humeda= st.sidebar.number_input("Masa de filtrado humedo (g)", value=65.00, format="%.4f")
        
        col_btn1, col_btn2 = st.sidebar.columns(2)
        guardar_corrida = col_btn1.button("Guardar corrida de filtración")
        limpiar_historial = col_btn2.button("Limpiar corridas de filtración")
        
        if limpiar_historial:
            st.session_state.HistorialdeFiltración=[]
            st.sidebar.success("Historial reiniciado")
        
        if guardar_corrida:
            try:
                tiempo=np.array([float(x) for x in input_tiempo.split()], dtype=float)
            except Exception as e:
                st.sidebar.error(f"Error procesando datos :{e}")
    else:
        st.info(f"Modulo de {operacion_base} {filtracion_base} seleccionado")
elif operacion_base == "Extracción":
    # Extracción
    a=2
    st.info(f"Modulo de {operacion_base} seleccionado")
    
elif operacion_base == "Separación":
    # Separación
    a =3
    st.info(f"Modulo de {operacion_base} seleccionado")
elif operacion_base == "Liofilización":
    # Liofilización
    a = 4
    st.info(f"Modulo de {operacion_base} seleccionado")
elif operacion_base == "Evaporación":
    # Evaporación
    a = 5
    st.info(f"Modulo de {operacion_base} seleccionado")
else:
    st.info("Seleccion una operacion para registrar los datos")
