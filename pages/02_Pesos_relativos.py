
import streamlit as st
import pandas as pd
import numpy as np
from io import BytesIO
import plotly.express as px

# ==========================================
# CONFIGURACIÓN
# ==========================================

st.set_page_config(
    page_title="Pesos relativos | Proyecto Irwin",
    page_icon="⚖️",
    layout="wide"
)

VERDE = "#2E7D5B"
VERDE_SUAVE = "#E2F1EA"

# ==========================================
# ENCABEZADO
# ==========================================

st.markdown(f"""
<div style="
    background:{VERDE_SUAVE};
    border-left:8px solid {VERDE};
    padding:24px;
    border-radius:12px;
">
    <h1 style="color:{VERDE}; margin:0;">
        Calculadora de pesos relativos
    </h1>
    <p style="color:#253B43;">
        Proyecto Irwin · Morfometría experimental
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.write(
    "Normalización del peso de órganos y tejidos "
    "respecto del peso corporal y la longitud tibial."
)

# ==========================================
# DATOS DEL ANIMAL
# ==========================================

st.header("1. Identificación del animal")

c1, c2, c3 = st.columns(3)

with c1:
    animal = st.text_input(
        "Identificación del animal"
    )

with c2:
    genotipo = st.selectbox(
        "Genotipo",
        ["C57", "GAL3 KO", "GAL1 KO", "Otro"]
    )

with c3:
    edad = st.number_input(
        "Edad (meses)",
        min_value=0.0,
        value=None,
        step=1.0
    )

c4, c5 = st.columns(2)

with c4:
    peso_corporal = st.number_input(
        "Peso corporal (g)",
        min_value=0.0,
        value=None,
        format="%.3f"
    )

with c5:
    tibia = st.number_input(
        "Longitud tibial (mm)",
        min_value=0.0,
        value=None,
        format="%.3f"
    )

# ==========================================
# INGRESO DE PESOS
# ==========================================

st.divider()
st.header("2. Peso de órganos y tejidos")

unidad = st.radio(
    "Unidad de las mediciones",
    ["Gramos (g)", "Miligramos (mg)"],
    horizontal=True
)

factor = 1000 if unidad == "Gramos (g)" else 1

simbolo = "g" if factor == 1000 else "mg"

organos = [
    "Corazón completo",
    "Ventrículo izquierdo",
    "Ventrículo derecho",
    "Riñón derecho",
    "Riñón izquierdo",
    "Hígado",
    "Pulmón derecho",
    "Pulmón izquierdo",
    "Bazo",
    "Tejido adiposo",
    "Aorta"
]

st.caption(
    "Dejá vacías las mediciones que no estén disponibles."
)

pesos = {}

columnas = st.columns(3)

for i, organo in enumerate(organos):

    with columnas[i % 3]:

        peso = st.number_input(
            f"{organo} ({simbolo})",
            min_value=0.0,
            value=None,
            step=0.001,
            format="%.4f",
            key=f"organo_{i}_{simbolo}"
        )

        if peso is not None and peso > 0:
            pesos[organo] = peso * factor
        else:
            pesos[organo] = np.nan

# ==========================================
# VARIABLES DERIVADAS
# ==========================================

pesos["Masa ventricular total"] = (
    pesos["Ventrículo izquierdo"]
    + pesos["Ventrículo derecho"]
)

pesos["Masa renal total"] = (
    pesos["Riñón derecho"]
    + pesos["Riñón izquierdo"]
)

pesos["Masa pulmonar total"] = (
    pesos["Pulmón derecho"]
    + pesos["Pulmón izquierdo"]
)

# ==========================================
# CÁLCULOS
# ==========================================

st.divider()
st.header("3. Resultados")

resultados = []

for organo, masa_mg in pesos.items():

    if pd.isna(masa_mg):
        continue

    relativo_pc = (
        masa_mg / peso_corporal
        if peso_corporal and peso_corporal > 0
        else np.nan
    )

    relativo_tibia = (
        masa_mg / tibia
        if tibia and tibia > 0
        else np.nan
    )

    porcentaje = (
        masa_mg / (peso_corporal * 1000) * 100
        if peso_corporal and peso_corporal > 0
        else np.nan
    )

    resultados.append({
        "Órgano": organo,
        "Peso absoluto (mg)": masa_mg,
        "Peso absoluto (g)": masa_mg / 1000,
        "Peso relativo (mg/g)": relativo_pc,
        "Índice tibial (mg/mm)": relativo_tibia,
        "Porcentaje corporal (%)": porcentaje
    })

df = pd.DataFrame(resultados)

if df.empty:
    st.info(
        "Ingresá al menos el peso de un órgano "
        "para obtener resultados."
    )

else:

    # ======================================
    # TABLA
    # ======================================

    st.dataframe(
        df.round(4),
        hide_index=True,
        use_container_width=True
    )

    # ======================================
    # GRÁFICOS INTERACTIVOS
    # ======================================

    st.divider()
    st.header("4. Visualización interactiva")

    variable = st.selectbox(
        "Seleccionar indicador",
        [
            "Peso absoluto (mg)",
            "Peso relativo (mg/g)",
            "Índice tibial (mg/mm)",
            "Porcentaje corporal (%)"
        ]
    )

    datos_grafico = df.dropna(
        subset=[variable]
    )

    if datos_grafico.empty:

        st.info(
            "Completá el peso corporal o la "
            "longitud tibial para calcular "
            "este indicador."
        )

    else:

        fig = px.bar(
            datos_grafico,
            x=variable,
            y="Órgano",
            orientation="h",
            color_discrete_sequence=[VERDE],
            text_auto=".3f"
        )

        fig.update_layout(
            template="plotly_white",
            height=500,
            yaxis_title="",
            xaxis_title=variable
        )

        fig.update_yaxes(
            autorange="reversed"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # ======================================
    # EXPORTACIÓN EXCEL
    # ======================================

    st.divider()
    st.header("5. Exportar resultados")

    exportar = df.copy()

    exportar.insert(
        0, "Animal", animal
    )

    exportar.insert(
        1, "Genotipo", genotipo
    )

    exportar.insert(
        2, "Edad (meses)", edad
    )

    exportar.insert(
        3, "Peso corporal (g)", peso_corporal
    )

    exportar.insert(
        4, "Longitud tibial (mm)", tibia
    )

    archivo = BytesIO()

    with pd.ExcelWriter(
        archivo,
        engine="openpyxl"
    ) as writer:

        exportar.to_excel(
            writer,
            sheet_name="Pesos relativos",
            index=False
        )

    st.download_button(
        label="Descargar resultados en Excel",
        data=archivo.getvalue(),
        file_name=f"Pesos_relativos_{animal or 'animal'}.xlsx",
        mime=(
            "application/vnd.openxmlformats-"
            "officedocument.spreadsheetml.sheet"
        )
    )

# ==========================================
# INFORMACIÓN METODOLÓGICA
# ==========================================

st.divider()

with st.expander("Fundamento de los cálculos"):

    st.latex(
        r"I_{PC}=\frac{Peso\ del\ órgano\ (mg)}"
        r"{Peso\ corporal\ (g)}"
    )

    st.latex(
        r"I_{LT}=\frac{Peso\ del\ órgano\ (mg)}"
        r"{Longitud\ tibial\ (mm)}"
    )

    st.latex(
        r"\%PC=\frac{Peso\ del\ órgano\ (g)}"
        r"{Peso\ corporal\ (g)}\times100"
    )

    st.write(
        "Los índices permiten describir el peso "
        "relativo de los órganos. No constituyen "
        "por sí solos evidencia de hipertrofia "
        "ni sustituyen un ajuste estadístico "
        "por tamaño corporal."
    )

st.caption(
    "Proyecto Irwin · Investigación cardiovascular · 2026"
)

st.divider()

if st.button("Volver al inicio"):
    st.session_state.pop("pagina", None)
    st.switch_page("app.py")