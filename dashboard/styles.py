APPLE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: "Manrope", sans-serif;
}

/* Ocultamos el "chrome" por defecto de Streamlit para que se sienta como
   una página web real, no como una app de prototipo. */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.stApp {
    background-color: #f5f6f8;
}

.block-container {
    padding-top: 3rem;
    padding-bottom: 4rem;
    max-width: 1100px;
}

/* ---------- ENCABEZADO ---------- */
.hero-eyebrow {
    font-size: 13px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #4f7396;
    margin-bottom: 10px;
}

.hero-title {
    font-size: 36px;
    font-weight: 800;
    letter-spacing: -0.01em;
    color: #1e2a35;
    line-height: 1.2;
    margin-bottom: 10px;
}

.hero-subtitle {
    font-size: 16px;
    font-weight: 400;
    color: #64748b;
    max-width: 680px;
    line-height: 1.6;
    margin-bottom: 32px;
    padding-bottom: 32px;
    border-bottom: 1px solid #e6e9ee;
}

/* ---------- TARJETAS KPI ---------- */
.kpi-card {
    background-color: #ffffff;
    border: 1px solid #e6e9ee;
    border-left: 4px solid var(--kpi-accent, #4f7396);
    border-radius: 14px;
    padding: 22px 22px;
    display: flex;
    align-items: center;
    gap: 16px;
    height: 100%;
    box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04);
}

.kpi-icon {
    flex-shrink: 0;
    width: 42px;
    height: 42px;
    border-radius: 10px;
    background-color: #f1f4f7;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 19px;
}

.kpi-number {
    font-size: 30px;
    font-weight: 800;
    letter-spacing: -0.01em;
    color: #1e2a35;
    line-height: 1.1;
}

.kpi-label {
    font-size: 13px;
    color: #64748b;
    font-weight: 500;
    margin-top: 2px;
}

/* ---------- TÍTULOS DE SECCIÓN ---------- */
.section-title {
    font-size: 26px;
    font-weight: 700;
    letter-spacing: -0.01em;
    margin-top: 64px;
    margin-bottom: 6px;
    color: #1e2a35;
}

.section-subtitle {
    font-size: 15px;
    color: #64748b;
    max-width: 640px;
    margin: 0 0 28px 0;
    line-height: 1.5;
}

/* ---------- TARJETAS DE GRÁFICOS ---------- */
/* Streamlit le da a st.container(key="...") una clase "st-key-<key>" en su
   contenedor real, así que estilizamos esa clase directamente en vez de
   depender de <div> HTML sueltos que Streamlit no deja anidar entre
   distintas llamadas a st.markdown/st.plotly_chart. */
div[class*="st-key-chart-"] {
    background-color: #ffffff;
    border: 1px solid #e6e9ee;
    border-radius: 16px;
    padding: 28px;
    margin-top: 20px;
    box-shadow: 0 1px 3px rgba(16, 24, 40, 0.04);
}

.chart-card-label {
    font-size: 14px;
    font-weight: 700;
    color: #1e2a35;
    margin-bottom: 16px;
}

/* ---------- FILAS DE GRÁFICOS RESPONSIVAS ---------- */
/* Streamlit no apila st.columns() por su cuenta en pantallas angostas;
   forzamos el wrap para que las tarjetas se lean bien en móvil. */
@media (max-width: 700px) {
    div[data-testid="stHorizontalBlock"] {
        flex-wrap: wrap;
    }
    div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }
}

/* ---------- SELECTOR DE CATEGORÍA (tabs subrayados) ---------- */
div[role="radiogroup"] {
    display: flex;
    flex-wrap: wrap;
    gap: 28px;
    background-color: transparent;
    padding: 0;
    border-radius: 0;
    border-bottom: 1px solid #e6e9ee;
    width: 100%;
    margin: 0 0 28px 0;
}

div[role="radiogroup"] label {
    background-color: transparent;
    border-radius: 0;
    border-bottom: 2px solid transparent;
    padding: 4px 2px 12px 2px;
    font-weight: 500;
    color: #64748b;
    margin-bottom: -1px;
}

div[role="radiogroup"] label:has(input:checked) {
    border-bottom-color: #3e5c76;
}

div[role="radiogroup"] label:has(input:checked) p {
    color: #1e2a35 !important;
    font-weight: 700;
}

/* ---------- FOOTER ---------- */
.footer-text {
    color: #94a0ac;
    font-size: 13px;
    margin-top: 80px;
    padding-top: 24px;
    border-top: 1px solid #e6e9ee;
    line-height: 1.6;
}

.footer-text a {
    color: #4f7396;
    text-decoration: none;
    font-weight: 600;
}
</style>
"""
