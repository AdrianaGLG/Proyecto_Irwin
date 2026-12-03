
import streamlit as st
from pathlib import Path
import base64

# ==========================================
# 1. CONFIGURACIÓN GENERAL
# ==========================================

st.set_page_config(
    page_title="Proyecto Irwin",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"

# ==========================================
# 2. IDENTIDAD VISUAL
# ==========================================

ETAPAS = [
    {
        "nombre": "Marco teórico",
        "color": "#B23A48",
        "suave": "#F7E4E7",
        "gif": "corazon_1_marco_teorico.gif",
        "descripcion": "Envejecimiento y remodelado cardíaco."
    },
    {
        "nombre": "Antecedentes",
        "color": "#D9822B",
        "suave": "#FDF0E0",
        "gif": "corazon_2_antecedentes.gif",
        "descripcion": "Evidencia científica y rol de las galectinas."
    },
    {
        "nombre": "Hipótesis y objetivos",
        "color": "#4F6D7A",
        "suave": "#E5ECEF",
        "gif": "corazon_3_hipotesis_objetivos.gif",
        "descripcion": "Preguntas y objetivos de investigación."
    },
    {
        "nombre": "Diseño experimental",
        "color": "#2E7D5B",
        "suave": "#E2F1EA",
        "gif": "corazon_4_diseno_experimental.gif",
        "descripcion": "Modelos animales y variables experimentales."
    },
    {
        "nombre": "Avances del período",
        "color": "#8C5E58",
        "suave": "#F1E7E5",
        "gif": "corazon_5_avances_periodo.gif",
        "descripcion": "Resultados y análisis de datos."
    },
    {
        "nombre": "Próximos pasos",
        "color": "#5E1A28",
        "suave": "#EBDDE0",
        "gif": "corazon_6_proximos_pasos.gif",
        "descripcion": "Planificación y perspectivas."
    }
]

# ==========================================
# 3. FUNCIONES VISUALES
# ==========================================


def mostrar_gif(nombre):
    ruta = ASSETS / nombre

    if ruta.exists():
        contenido = base64.b64encode(
            ruta.read_bytes()
        ).decode("utf-8")

        html = (
            f'<img src="data:image/gif;base64,{contenido}" '
            'style="width:100%; border-radius:15px; display:block;" '
            'alt="Corazón animado">'
        )

        st.html(html)

    else:
        st.warning(f"Imagen pendiente: {nombre}")

def encabezado(etapa):
    st.markdown(
        f"""
        <div style="
            background:{etapa['suave']};
            border-left:8px solid {etapa['color']};
            padding:22px;
            border-radius:12px;
            margin-bottom:25px;
        ">
            <h1 style="
                color:{etapa['color']};
                margin:0;
            ">
                {etapa['nombre']}
            </h1>
            <p style="color:#253B43;">
                {etapa['descripcion']}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 4. ESTILOS GENERALES
# ==========================================

st.markdown("""
<style>

h1, h2, h3 {
    color: #5E1A28;
}

[data-testid="stSidebar"] {
    background-color: #F7E4E7;
}

.stButton > button {
    border-radius: 10px;
    width: 100%;
    font-weight: 600;
}

.block-container {
    padding-top: 2rem;
    max-width: 1400px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 5. NAVEGACIÓN
# ==========================================

OPCIONES = (
    ["Inicio"]
    + [e["nombre"] for e in ETAPAS]
    + [
        "Calculadora cardíaca",
        "Calculadora de pesos relativos"
    ]
)

if "pagina" not in st.session_state:
    st.session_state.pagina = "Inicio"


def navegar(nombre):
    st.session_state.pagina = nombre


with st.sidebar:

    st.title("Proyecto Irwin")

    st.caption(
        "Plataforma de investigación cardiovascular"
    )

    st.divider()

    pagina = st.radio(
        "Navegación",
        OPCIONES,
        key="pagina"
    )

    st.divider()

    st.markdown("### Proyecto doctoral")

    st.write("Galectinas y envejecimiento cardíaco")

    st.caption(
        "Mgtr. Irwin Yamid Maldonado Pérez"
    )

    st.caption("BIOMED · UCA-CONICET")

    st.divider()

    st.caption("Versión 0.1.0 · 2026")


# ==========================================
# 6. PÁGINA PRINCIPAL
# ==========================================

if pagina == "Inicio":

    st.title("Proyecto Irwin")

    st.subheader(
        "Galectinas y envejecimiento cardíaco"
    )

    st.write(
        "Plataforma interactiva para la "
        "caracterización experimental, "
        "morfométrica y estadística "
        "del envejecimiento cardíaco."
    )

    st.markdown("""
    <svg viewBox="0 0 800 45"
         width="100%" height="45">
        <path
            d="M0 25 H320 L330 20 L340 25
               H355 L365 5 L375 40 L385 25
               H420 Q440 5 460 25 H800"
            fill="none"
            stroke="#B23A48"
            stroke-width="2"
        />
    </svg>
    """, unsafe_allow_html=True)

    st.header("Etapas de investigación")

    columnas = st.columns(3)

    for i, etapa in enumerate(ETAPAS):

        with columnas[i % 3]:

            with st.container(border=True):

                mostrar_gif(etapa["gif"])

                st.markdown(
                    f"""
                    <h3 style="
                        color:{etapa['color']};
                        font-size:20px;
                    ">
                        {i+1}. {etapa['nombre']}
                    </h3>
                    """,
                    unsafe_allow_html=True
                )

                st.write(etapa["descripcion"])

                st.button(
                    "Explorar sección",
                    key=f"etapa_{i}",
                    on_click=navegar,
                    args=(etapa["nombre"],)
                )

    st.divider()

    st.header("Herramientas científicas")

    st.button(
        "Abrir calculadora cardíaca",
        on_click=navegar,
        args=("Calculadora cardíaca",)
    )


# ==========================================
# 7. CALCULADORA CARDÍACA
# ==========================================

elif pagina == "Calculadora de pesos relativos":

    ruta_calculadora = BASE_DIR / "pages" / "02_Pesos_relativos.py"

    if ruta_calculadora.is_file():
        st.switch_page("pages/02_Pesos_relativos.py")
    else:
        st.warning("No se encontró el archivo de la calculadora de pesos relativos.")

elif pagina == "Calculadora cardíaca":

    st.title("Calculadora cardíaca")

    st.write(
        "Cálculo de índices morfométricos "
        "en modelos animales."
    )

    col1, col2 = st.columns(2)

    with col1:

        identificador = st.text_input(
            "Identificación del animal"
        )

        genotipo = st.selectbox(
            "Genotipo",
            ["C57", "GAL3 KO", "GAL1 KO"]
        )

        edad = st.number_input(
            "Edad (meses)",
            min_value=0.0,
            value=24.0
        )

        peso = st.number_input(
            "Peso corporal (g)",
            min_value=0.01,
            value=35.0
        )

    with col2:

        vi = st.number_input(
            "Ventrículo izquierdo (mg)",
            min_value=0.01,
            value=130.0
        )

        vd = st.number_input(
            "Ventrículo derecho (mg)",
            min_value=0.01,
            value=45.0
        )

        tibia = st.number_input(
            "Longitud tibial (mm)",
            min_value=0.01,
            value=18.0
        )

    masa = vi + vd

    st.divider()

    st.header("Resultados")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Masa ventricular",
        f"{masa:.2f} mg"
    )

    c2.metric(
        "VI / Peso corporal",
        f"{vi/peso:.2f} mg/g"
    )

    c3.metric(
        "VI / Tibia",
        f"{vi/tibia:.2f} mg/mm"
    )

    c4, c5, c6 = st.columns(3)

    c4.metric(
        "Masa ventricular / Tibia",
        f"{masa/tibia:.2f} mg/mm"
    )

    c5.metric(
        "VD / Tibia",
        f"{vd/tibia:.2f} mg/mm"
    )

    c6.metric(
        "Relación VD / VI",
        f"{vd/vi:.3f}"
    )

    st.caption(
        "Los valores iniciales son ilustrativos. "
        "Los índices calculados no constituyen "
        "por sí solos un diagnóstico de hipertrofia."
    )


# ==========================================
# 8. SECCIONES DE INVESTIGACIÓN
# ==========================================

else:

    etapa = next(
        (e for e in ETAPAS if e["nombre"] == pagina),
        None
    )

    if etapa is None:
        st.warning("La sección seleccionada no está disponible.")
        st.stop()

    encabezado(etapa)

    col1, col2 = st.columns([1, 3])

    with col1:
        mostrar_gif(etapa["gif"])

    with col2:

        if pagina == "Marco teórico":

            st.subheader("Envejecimiento cardíaco")

            st.write(
                "Cambios morfológicos, "
                "moleculares y funcionales "
                "asociados al envejecimiento."
            )

        elif pagina == "Antecedentes":

            st.subheader("Galectinas")

            st.write(
                "Participación de Gal-1 y Gal-3 "
                "en los mecanismos asociados "
                "al remodelado cardíaco."
            )

        elif pagina == "Hipótesis y objetivos":

            st.subheader("Hipótesis de trabajo")

            st.write(
                "Evaluar el posible papel protector "
                "de las galectinas frente a la "
                "hipertrofia, fibrosis y disfunción "
                "ventricular durante el envejecimiento."
            )

        elif pagina == "Diseño experimental":

            st.subheader("Modelos animales")

            st.write("C57BL/6J · GAL3 KO · GAL1 KO")

            st.subheader("Puntos de corte previstos")

            edades = st.columns(4)

            for columna, edad in zip(
                edades, [6, 12, 18, 24]
            ):
                columna.metric(
                    "Edad",
                    f"{edad} meses"
                )

        elif pagina == "Avances del período":

            st.subheader("Resultados experimentales")

            st.info(
                "Próximamente incorporaremos "
                "la base experimental, los gráficos "
                "interactivos y el análisis estadístico."
            )

            st.button(
                "Calcular índices cardíacos",
                on_click=navegar,
                args=("Calculadora cardíaca",)
            )

        elif pagina == "Próximos pasos":

            st.subheader("Planificación")

            st.write(
                "Integración de datos morfométricos, "
                "hemodinámicos, histológicos "
                "y moleculares."
            )

    st.divider()

    st.button(
        "Volver al inicio",
        on_click=navegar,
        args=("Inicio",)
    )


# ==========================================
# 9. PIE DE PÁGINA
# ==========================================

st.divider()

st.caption(
    "Proyecto Irwin · Investigación cardiovascular · 2026"
)
