from pathlib import Path
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Análisis Exploratorio de Datos",
    layout="wide"
)
ROOT_DIR = Path(__file__).resolve().parents[2]
archivo = ROOT_DIR / "data" / "processed" / "dataset_limpio.csv"

if not archivo.exists():
    archivo = Path("data/processed/dataset_limpio.csv")

if not archivo.exists():
    archivo = Path("../data/processed/dataset_limpio.csv")

try:
    df = pd.read_csv(archivo)
except FileNotFoundError:
    st.error(f"❌ No se pudo encontrar el archivo CSV en ninguna de las siguientes rutas mapeadas:\n\n"
             f"1. `{ROOT_DIR / 'data' / 'processed' / 'dataset_limpio.csv'}`\n"
             f"2. `data/processed/dataset_limpio.csv`\n\n"
             f"Por favor, verifica que el archivo realmente se llame `dataset_limpio.csv` y esté dentro de `data/processed/`.")
    st.stop()

st.title("Análisis Exploratorio de Datos")

st.write(
    """
    Esta sección presenta un resumen visual del conjunto de datos.
    Se incluyen gráficos descriptivos que permiten comprender el
    comportamiento de las principales variables.
    """
)

st.divider()

col1, col2, col3 = st.columns(3)
col1.metric("Registros", len(df))
col2.metric("Variables", len(df.columns))
col3.metric("Valores faltantes", int(df.isnull().sum().sum()))

st.divider()

opcion = st.radio(
    "Seleccione una visualización",
    (
        "Distribución de edades",
        "Planes de suscripción",
        "Tiempo de visualización por plan",
        "Edad vs tiempo de visualización",
        "Correlación"
    )
)

if opcion == "Distribución de edades":
    fig, ax = plt.subplots(figsize=(8,4))
    ax.hist(df["edad"], bins=20)
    ax.set_title("Distribución de edades")
    ax.set_xlabel("Edad")
    ax.set_ylabel("Frecuencia")
    st.pyplot(fig)
    st.write(
        """
        La mayor concentración de usuarios corresponde a edades intermedias,
        mientras que las edades extremas aparecen con menor frecuencia.
        """
    )

elif opcion == "Planes de suscripción":
    fig, ax = plt.subplots(figsize=(7,4))
    df["plan_suscripcion"].value_counts().plot(kind="bar", ax=ax)
    ax.set_title("Usuarios por plan")
    ax.set_xlabel("Plan")
    ax.set_ylabel("Cantidad")
    st.pyplot(fig)
    st.write(
        """
        El gráfico permite comparar la cantidad de usuarios registrados
        en cada tipo de plan de suscripción.
        """
    )

elif opcion == "Tiempo de visualización por plan":
    fig, ax = plt.subplots(figsize=(8,5))
    plt.ylim(200, 3000)
    df.boxplot(
        column="tiempo_visualizacion_min",
        by="plan_suscripcion",
        ax=ax
    )
    plt.suptitle("")
    ax.set_title("Tiempo mensual según el plan")
    ax.set_xlabel("Plan")
    ax.set_ylabel("Minutos")
    st.pyplot(fig)
    st.write(
        """
        Se observan diferencias entre los planes respecto al tiempo de
        visualización mensual de los usuarios.
        """
    )

elif opcion == "Edad vs tiempo de visualización":
    fig, ax = plt.subplots(figsize=(8,5))
    plt.ylim(200, 3000)
    ax.scatter(
        df["edad"],
        df["tiempo_visualizacion_min"],
        alpha=0.6
    )
    ax.set_title("Edad y tiempo de visualización")
    ax.set_xlabel("Edad")
    ax.set_ylabel("Minutos por mes")
    st.pyplot(fig)
    st.write(
        """
        La dispersión de los puntos indica que no existe una relación lineal
        evidente entre ambas variables.
        """
    )

elif opcion == "Correlación":
    columnas = [
        "edad",
        "tiempo_visualizacion_min",
        "tickets_soporte_cliente"
    ]
    correlacion = df[columnas].corr()
    fig, ax = plt.subplots(figsize=(6,5))
    imagen = ax.imshow(correlacion)
    ax.set_xticks(range(len(columnas)))
    ax.set_yticks(range(len(columnas)))
    ax.set_xticklabels(columnas, rotation=45, ha="right")
    ax.set_yticklabels(columnas)
    for i in range(len(columnas)):
        for j in range(len(columnas)):
            ax.text(
                j,
                i,
                f"{correlacion.iloc[i, j]:.2f}",
                ha="center",
                va="center"
            )
    plt.colorbar(imagen)
    st.pyplot(fig)
    st.write(
        """
        La matriz resume el grado de relación lineal existente entre las
        variables numéricas seleccionadas.
        """
    )

st.divider()

st.subheader("Vista previa del conjunto de datos")
st.dataframe(df.head(), use_container_width=True)