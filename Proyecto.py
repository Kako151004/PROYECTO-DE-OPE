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


# Menu
st.sidebar.header("Tipo de operación")
operacion_base=st.sidebar.selectbox("Selecciona la operación",st.session_state.ListadeOperaciones)
if operacion_base == "Filtración":
    filtracion_base = st.sidebar.selectbox("Selecciona el tipo de filtración", st.session_state.TipodeFiltración)
    if filtracion_base == "Presión Constante":
        st.info(f"Modulo de {operacion_base} {filtracion_base} seleccionado")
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
