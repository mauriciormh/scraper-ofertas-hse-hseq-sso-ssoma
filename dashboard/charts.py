import plotly.graph_objects as go
import pandas as pd


def hex_a_rgba(color_hex: str, alpha: float) -> str:
    """Convierte un color "#rrggbb" a "rgba(r,g,b,alpha)" para usarlo en
    rellenos semitransparentes (radar, fondos de íconos)."""
    color_hex = color_hex.lstrip("#")
    r, g, b = (int(color_hex[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alpha})"


def grafico_barras_horizontal(df: pd.DataFrame, columna_valor: str, columna_conteo: str, color: str = "#3e5c76"):
    """
    Genera un gráfico de barras horizontales minimalista: sin líneas de
    cuadrícula, sin bordes, fondo transparente (para integrarse con la
    tarjeta blanca de fondo), y un único color de acento turquesa.
    """
    df_ordenado = df.sort_values(columna_conteo, ascending=True)

    fig = go.Figure(go.Bar(
        x=df_ordenado[columna_conteo],
        y=df_ordenado[columna_valor],
        orientation="h",
        marker_color=color,
        text=[f"{valor:.0f}%" for valor in df_ordenado[columna_conteo]],
        textposition="outside",
        textfont=dict(color="#1e2a35", size=13),
    ))

    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Manrope, sans-serif", color="#1e2a35", size=14),
        margin=dict(l=0, r=45, t=10, b=10),
        xaxis=dict(
            showgrid=False, showticklabels=False, zeroline=False,
            range=[0, df_ordenado[columna_conteo].max() * 1.3],
        ),
        yaxis=dict(showgrid=False, zeroline=False),
        height=max(320, len(df_ordenado) * 42),
        showlegend=False,
    )

    return fig


def grafico_radar(df: pd.DataFrame, columna_categoria: str, columna_valor: str, color: str = "#b98b6d"):
    """
    Gráfico radar minimalista para comparar el peso relativo (%) de varias
    categorías entre sí en un solo vistazo.
    """
    categorias = df[columna_categoria].tolist()
    valores = df[columna_valor].tolist()
    # Cerramos el polígono repitiendo el primer punto al final.
    categorias_cerradas = categorias + [categorias[0]]
    valores_cerrados = valores + [valores[0]]

    fig = go.Figure(go.Scatterpolar(
        r=valores_cerrados,
        theta=categorias_cerradas,
        fill="toself",
        fillcolor=hex_a_rgba(color, 0.25),
        line=dict(color=color, width=2),
        marker=dict(size=6, color=color),
        text=[f"{valor:.0f}%" for valor in valores_cerrados],
        hovertemplate="%{theta}: %{text}<extra></extra>",
    ))

    fig.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(showticklabels=False, showline=False, gridcolor="#e6e9ee"),
            angularaxis=dict(gridcolor="#e6e9ee", color="#1e2a35", tickfont=dict(size=12)),
            domain=dict(x=[0.2, 0.78], y=[0.12, 0.88]),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Manrope, sans-serif", color="#1e2a35", size=13),
        margin=dict(l=20, r=40, t=20, b=20),
        height=360,
        showlegend=False,
    )

    return fig
