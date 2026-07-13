from pathlib import Path
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

st.set_page_config(
    page_title="Análisis de Componentes Principales",
    layout="wide"
)

ROOT_DIR = Path(__file__).resolve().parents[2]
archivo = ROOT_DIR / "data" / "processed" / "dataset_limpio.csv"

try:
    df = pd.read_csv(archivo)
except FileNotFoundError:
    st.error(f"No se encontró el archivo:\n{archivo}")
    st.stop()

st.title("Análisis de Componentes Principales")
st.write(
    "Esta sección permite reducir la dimensionalidad del conjunto de datos "
    "para identificar patrones y relaciones entre las variables numéricas."
)

st.divider()

st.subheader("Vista general del conjunto de datos")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Registros", len(df))
with col2:
    st.metric("Variables", len(df.columns))
with col3:
    st.metric("Variables numéricas", len(df.select_dtypes(include=np.number).columns))

st.dataframe(df.head(), use_container_width=True)

st.divider()

numeric_columns = df.select_dtypes(include=np.number).columns.tolist()

if len(numeric_columns) < 2:
    st.error("El conjunto de datos debe contener al menos dos variables numéricas.")
    st.stop()

st.subheader("Configuración del análisis")

features = st.multiselect(
    "Seleccione las variables numéricas",
    numeric_columns,
    default=numeric_columns[:min(4, len(numeric_columns))]
)

if len(features) < 2:
    st.warning("Seleccione al menos dos variables.")
    st.stop()

X = df[features]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

max_components = len(features)

n_components = st.slider(
    "Cantidad de componentes principales",
    min_value=2,
    max_value=max_components,
    value=min(2, max_components)
)

pca = PCA(n_components=n_components)
X_pca = pca.fit_transform(X_scaled)

explained = pca.explained_variance_ratio_
cum_explained = np.cumsum(explained)

st.divider()

st.subheader("Varianza explicada")

fig, ax = plt.subplots(figsize=(7,4))
ax.plot(
    range(1, len(cum_explained)+1),
    cum_explained,
    marker="o",
    linewidth=2
)
ax.set_xlabel("Número de componentes")
ax.set_ylabel("Varianza acumulada")
ax.set_ylim(0, 1.05)
ax.grid(True)
st.pyplot(fig)

variance_df = pd.DataFrame({
    "Componente": [f"PC{i+1}" for i in range(len(explained))],
    "Varianza": explained,
    "Varianza acumulada": cum_explained
})
st.dataframe(variance_df, use_container_width=True)

columns_pca = [f"PC{i+1}" for i in range(n_components)]
df_pca = pd.DataFrame(X_pca, columns=columns_pca)

categorical_columns = df.select_dtypes(exclude=np.number).columns.tolist()

st.divider()

st.subheader("Visualización del PCA")

if categorical_columns:
    color_column = st.selectbox(
        "Agrupar por",
        categorical_columns
    )

    df_pca[color_column] = df[color_column].values

    fig2, ax2 = plt.subplots(figsize=(8,6))
    categories = df_pca[color_column].astype(str).unique()

    for category in categories:
        mask = df_pca[color_column].astype(str) == category
        ax2.scatter(
            df_pca.loc[mask, "PC1"],
            df_pca.loc[mask, "PC2"],
            label=category,
            alpha=0.7
        )

    ax2.set_xlabel("Primer componente")
    ax2.set_ylabel("Segundo componente")
    ax2.set_title("Distribución de los datos en el espacio PCA")
    ax2.legend()
    st.pyplot(fig2)

else:
    fig2, ax2 = plt.subplots(figsize=(8,6))
    ax2.scatter(
        df_pca["PC1"],
        df_pca["PC2"],
        alpha=0.7
    )
    ax2.set_xlabel("Primer componente")