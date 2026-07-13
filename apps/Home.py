import streamlit as st
from pathlib import Path
import pandas as pd

from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT_DIR / "data" / "processed" / "dataset_limpio.csv"

df = pd.read_csv(DATA_PATH)

# -----------------------------
# Configuración de la página
# -----------------------------
st.set_page_config(
    page_title="Plataforma de Streaming",
    page_icon="🎬",
    layout="wide"
)

# -----------------------------
# Título principal
# -----------------------------
st.title("🎬 Análisis de Usuarios de una Plataforma de Streaming")

st.markdown(
"""
Bienvenido a la aplicación interactiva desarrollada para el proyecto de *Minería de Datos 1*

En esta aplicación podrás explorar el conjunto de datos, conocer el análisis exploratorio realizado,
visualizar los resultados del PCA y consultar las conclusiones finales del estudio.
"""
)

st.divider()

# -----------------------------
# Información general
# -----------------------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("👩‍🎓 Integrantes")

    st.write("""Escobedo M. Tobias y Pieroni Agustina""")

with col2:

    st.subheader("📚 Información")

    st.write("""
*Materia:* Minería de Datos
             
*Profesor: Fernando Mubarqui*

*Trabajo Práctico Integrador*

*Fecha:* Julio 2026
""")

st.divider()

# -----------------------------
# Objetivo
# -----------------------------

st.subheader("🎯 Objetivo")

st.write("""
Analizar el comportamiento de los usuarios de una plataforma de streaming mediante técnicas de preparación de datos,
Análisis Exploratorio de Datos (EDA) y Análisis de Componentes Principales (PCA), con el fin de identificar patrones
que contribuyan a una mejor comprensión del uso de la plataforma.
""")

st.divider()

st.subheader("📂 Dataset")

st.write(
    "El conjunto de datos utilizado en este proyecto se encuentra almacenado "
    "y versionado en nuestro repositorio de GitHub. Puedes acceder directamente al "
    "directorio de datos utilizando el siguiente botón:"
)

# ⚠️ REEMPLAZA ESTA URL CON EL LINK REAL DE TU CARPETA EN GITHUB ⚠️
url_github_data = "https://github.com/tobiasmiranda38-ai/P1_Mineria_Datos_1/tree/416fb50b3a60db911a307736df4592e91ef104d6/data"

st.link_button("🌐 Ir a la carpeta de datos en GitHub", url_github_data, type="primary")

st.markdown(f"*(También puedes hacer clic en este [enlace directo a GitHub]({url_github_data})).*")