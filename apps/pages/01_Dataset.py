from pathlib import Path
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Exploración del Dataset",
    layout="wide"
)

ROOT_DIR = Path(__file__).resolve().parents[2]
archivo = ROOT_DIR / "data" / "processed" / "dataset_limpio.csv"

try:
    df = pd.read_csv(archivo)
except FileNotFoundError:
    st.error(f"❌ No se encontró el archivo en la ruta:\n\n`{archivo}`\n\nAsegúrate de que la carpeta `processed` y el archivo `dataset_limpio.csv` existan dentro de `data`.")
    st.stop()

with st.sidebar:
    st.title("Dataset")
    st.markdown("### Resumen")
    st.write(f"**Registros:** {len(df)}")
    st.write(f"**Variables:** {len(df.columns)}")
    
    if 'pais' in df.columns:
        st.write(f"**Países:** {df['pais'].nunique()}")
    if 'plan_suscripcion' in df.columns:
        st.write(f"**Planes:** {df['plan_suscripcion'].nunique()}")

st.title("Exploración del Conjunto de Datos")
st.caption(
    "En esta sección se presenta una visión general del conjunto de datos "
    "empleado para el análisis, mostrando su estructura, calidad y las "
    "transformaciones realizadas durante la etapa de preparación."
)
st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Registros", len(df))

with col2:
    st.metric("Variables", len(df.columns))

with col3:
    valores_pais = df["pais"].nunique() if 'pais' in df.columns else "N/A"
    st.metric("Países", valores_pais)

with col4:
    valores_plan = df["plan_suscripcion"].nunique() if 'plan_suscripcion' in df.columns else "N/A"
    st.metric("Planes", valores_plan)

st.divider()

st.subheader("Primeras filas del dataset")
st.dataframe(
    df.head(15),
    use_container_width=True,
    hide_index=True
)
st.divider()

st.subheader("Información de las variables")
info = pd.DataFrame({
    "Variable": df.columns,
    "Tipo de dato": df.dtypes.astype(str),
    "Valores nulos": df.isna().sum().values
})
st.dataframe(
    info,
    use_container_width=True,
    hide_index=True
)
st.divider()

st.subheader("Calidad de los datos")
c1, c2 = st.columns(2)

with c1:
    st.info(f"Valores faltantes totales: {df.isna().sum().sum()}")

with c2:
    st.info(f"Registros duplicados: {df.duplicated().sum()}")

st.divider()

st.subheader("Resumen estadístico")
st.dataframe(
    df.describe(include="all"),
    use_container_width=True
)
st.divider()

with st.expander("Transformaciones aplicadas al conjunto de datos"):
    st.markdown("""
- Eliminación de registros duplicados.
- Corrección de categorías inconsistentes.
- Normalización de texto.
- Conversión de fechas al formato `datetime`.
- Tratamiento de valores faltantes.
- Tratamiento de valores atípicos mediante el método IQR.
- Generación del conjunto de datos limpio utilizado para el análisis.
""")

st.success("El conjunto de datos se cargó correctamente y está listo para su exploración.")