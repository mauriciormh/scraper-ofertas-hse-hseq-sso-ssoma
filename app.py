import streamlit as st

from dashboard.data import (
    cargar_avisos,
    cargar_palabras_clave,
    cargar_funciones,
    cargar_requisitos,
    calcular_kpis,
    top_n_por_categoria,
    avisos_por_ubicacion,
    top_palabras_en_textos,
    top_temas,
    distribucion_categorias,
)
from dashboard.charts import grafico_barras_horizontal, grafico_radar
from dashboard.styles import APPLE_CSS


st.set_page_config(page_title="Bumeran Insights", page_icon="📊", layout="wide")
st.markdown(APPLE_CSS, unsafe_allow_html=True)

# ---------- CARGA DE DATOS ----------
df_avisos = cargar_avisos()
df_palabras = cargar_palabras_clave()
df_funciones = cargar_funciones()
df_requisitos = cargar_requisitos()
kpis = calcular_kpis(df_avisos, df_palabras)

# ---------- HERO ----------
st.markdown(f"""
<div class="hero-eyebrow">SSOMA · Inteligencia de mercado laboral</div>
<div class="hero-title">Qué exige realmente el mercado</div>
<div class="hero-subtitle">
{kpis['total_avisos']} ofertas de empleo reales, analizadas para revelar qué exige
realmente el mercado laboral peruano en Seguridad, Salud Ocupacional y Medio Ambiente.
</div>
""", unsafe_allow_html=True)

# ---------- TARJETAS KPI ----------
col1, col2, col3, col4 = st.columns(4)
kpi_data = [
    (col1, kpis["total_avisos"], "Avisos analizados", "📄", "#3e5c76"),
    (col2, kpis["empresas_unicas"], "Empresas distintas", "🏢", "#4f7396"),
    (col3, kpis["ubicaciones_unicas"], "Ubicaciones", "📍", "#b98b6d"),
    (col4, kpis["promedio_experiencia"], "Años de experiencia (prom.)", "⏱️", "#7c9885"),
]
for col, numero, etiqueta, icono, color in kpi_data:
    col.markdown(f"""
    <div class="kpi-card" style="--kpi-accent: {color};">
        <div class="kpi-icon">{icono}</div>
        <div>
            <div class="kpi-number">{numero}</div>
            <div class="kpi-label">{etiqueta}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------- LO QUE PIDE EL MERCADO (categoría + radar, en una fila) ----------
st.markdown("""
<div class="section-title">Lo que pide el mercado</div>
<div class="section-subtitle">Selecciona una categoría para ver qué es lo más solicitado, y cómo se reparte el interés frente a las demás.</div>
""", unsafe_allow_html=True)

CATEGORIAS = {
    "Carreras": ("carreras", "#3e5c76"),
    "Cursos": ("cursos", "#4f7396"),
    "Competencias": ("competencias_blandas", "#6b8fae"),
    "Normativa": ("normativa", "#8fabc4"),
    "Software": ("software", "#b3c8d8"),
}

seleccion = st.radio(
    "Categoría",
    list(CATEGORIAS.keys()),
    horizontal=True,
    label_visibility="collapsed",
)
categoria_columna, color_acento = CATEGORIAS[seleccion]
df_top = top_n_por_categoria(df_palabras, categoria_columna, n=10)

col_categoria, col_radar = st.columns([3, 2])

with col_categoria:
    with st.container(key="chart-categoria"):
        st.markdown(f'<div class="chart-card-label">Top 10 en {seleccion.lower()}</div>', unsafe_allow_html=True)
        if len(df_top) > 0:
            fig = grafico_barras_horizontal(df_top, "valor", "porcentaje", color=color_acento)
            st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
        else:
            st.info("Todavía no hay suficientes datos en esta categoría.")

with col_radar:
    with st.container(key="chart-radar"):
        st.markdown('<div class="chart-card-label">Peso por categoría</div>', unsafe_allow_html=True)
        df_radar = distribucion_categorias(
            df_palabras, {etiqueta: columna for etiqueta, (columna, _) in CATEGORIAS.items()}
        )
        fig_radar = grafico_radar(df_radar, "categoria", "porcentaje", color="#b98b6d")
        st.plotly_chart(fig_radar, width="stretch", config={"displayModeBar": False})

# ---------- UBICACIONES ----------
st.markdown("""
<div class="section-title">¿Dónde está la demanda?</div>
<div class="section-subtitle">Distribución geográfica de los avisos analizados.</div>
""", unsafe_allow_html=True)

df_ubicaciones = avisos_por_ubicacion(df_avisos)
with st.container(key="chart-ubicaciones"):
    fig_ubicaciones = grafico_barras_horizontal(df_ubicaciones, "ubicacion", "porcentaje", color="#3e5c76")
    st.plotly_chart(fig_ubicaciones, width="stretch", config={"displayModeBar": False})

# ---------- FUNCIONES Y REQUISITOS MÁS MENCIONADOS ----------
st.markdown("""
<div class="section-title">El lenguaje del mercado</div>
<div class="section-subtitle">
Las funciones y requisitos se redactan de forma distinta en cada aviso, así que en vez de
comparar frases completas, contamos qué palabras clave se repiten más entre todas ellas.
</div>
""", unsafe_allow_html=True)

col_a, col_b = st.columns(2)

with col_a:
    with st.container(key="chart-funciones"):
        st.markdown('<div class="chart-card-label">Funciones más mencionadas</div>', unsafe_allow_html=True)
        df_top_funciones = top_temas(df_funciones, top_n=10)
        if len(df_top_funciones) > 0:
            fig_funciones = grafico_barras_horizontal(df_top_funciones, "valor", "porcentaje", color="#3e5c76")
            st.plotly_chart(fig_funciones, width="stretch", config={"displayModeBar": False})
        else:
            st.info("Corre `python nlp/clasificar_con_ia.py` para generar este gráfico.")

with col_b:
    with st.container(key="chart-requisitos"):
        st.markdown('<div class="chart-card-label">Requisitos más mencionados</div>', unsafe_allow_html=True)
        df_top_requisitos = top_temas(df_requisitos, top_n=10)
        if len(df_top_requisitos) > 0:
            fig_requisitos = grafico_barras_horizontal(df_top_requisitos, "valor", "porcentaje", color="#b98b6d")
            st.plotly_chart(fig_requisitos, width="stretch", config={"displayModeBar": False})
        else:
            st.info("Corre `python nlp/clasificar_con_ia.py` para generar este gráfico.")

# ---------- FOOTER ----------
st.markdown("""
<div class="footer-text">
Datos extraídos de Bumeran Perú con un scraper propio en Python (Playwright + BeautifulSoup + SQLite).<br>
Proyecto de portafolio de análisis de datos — actualiza este enlace con tu repositorio real.
</div>
""", unsafe_allow_html=True)
