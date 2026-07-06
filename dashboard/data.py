import re
import sqlite3
import unicodedata
from collections import Counter

import pandas as pd
import streamlit as st

RUTA_BASE_DATOS = "bumeran_avisos.db"


# Palabras sin significado propio (artículos, preposiciones, conectores) que
# descartamos al contar frecuencia de palabras en funciones y requisitos.
# Sin esta lista, el ranking estaría dominado por "de", "la", "para", etc.
STOPWORDS_ES = {
    "de", "la", "que", "el", "en", "y", "a", "los", "del", "se", "las", "por", "un",
    "para", "con", "no", "una", "su", "al", "lo", "como", "mas", "pero", "sus", "le",
    "ya", "o", "este", "si", "porque", "esta", "entre", "cuando", "muy", "sin", "sobre",
    "tambien", "me", "hasta", "hay", "donde", "desde", "todo", "nos", "durante",
    "todos", "uno", "les", "ni", "contra", "otros", "ese", "eso", "ante", "ellos", "e",
    "esto", "mi", "antes", "algunos", "unos", "otro", "otras", "otra",
    "tanto", "esa", "estos", "mucho", "cual", "poco", "ella", "estar", "estas",
    "algunas", "algo", "nosotros", "mis", "tu", "te", "ti", "tus", "esos", "esas",
    "es", "son", "ser", "fue", "eran", "sea", "seran", "ha", "han", "sido", "estan",
    "tiene", "tienen", "puede", "pueden", "debe", "deben", "asi", "cada", "segun",
    "dentro", "acuerdo", "correspondiente", "correspondientes", "sea", "años", "año",
}


@st.cache_data
def cargar_avisos() -> pd.DataFrame:
    conexion = sqlite3.connect(RUTA_BASE_DATOS)
    df = pd.read_sql_query("SELECT * FROM avisos", conexion)
    conexion.close()
    return df


@st.cache_data
def cargar_palabras_clave() -> pd.DataFrame:
    conexion = sqlite3.connect(RUTA_BASE_DATOS)
    df = pd.read_sql_query("SELECT * FROM palabras_clave", conexion)
    conexion.close()
    return df


@st.cache_data
def cargar_funciones() -> pd.DataFrame:
    conexion = sqlite3.connect(RUTA_BASE_DATOS)
    df = pd.read_sql_query("SELECT * FROM funciones", conexion)
    conexion.close()
    return df


@st.cache_data
def cargar_requisitos() -> pd.DataFrame:
    conexion = sqlite3.connect(RUTA_BASE_DATOS)
    df = pd.read_sql_query("SELECT * FROM requisitos", conexion)
    conexion.close()
    return df


def calcular_kpis(df_avisos: pd.DataFrame, df_palabras: pd.DataFrame) -> dict:
    """
    Calcula las métricas principales que se muestran en las tarjetas
    superiores del dashboard.
    """
    total_avisos = len(df_avisos)
    empresas_unicas = df_avisos["empresa"].nunique()
    ubicaciones_unicas = df_avisos["ubicacion"].nunique()

    # Los años de experiencia se guardaron como texto en la categoría
    # "anios_experiencia_mencionados" de la tabla palabras_clave.
    # Los convertimos a número para poder promediarlos.
    anios = df_palabras[df_palabras["categoria"] == "anios_experiencia_mencionados"]["valor"]
    anios_numericos = pd.to_numeric(anios, errors="coerce").dropna()
    promedio_experiencia = round(anios_numericos.mean(), 1) if len(anios_numericos) > 0 else 0

    return {
        "total_avisos": total_avisos,
        "empresas_unicas": empresas_unicas,
        "ubicaciones_unicas": ubicaciones_unicas,
        "promedio_experiencia": promedio_experiencia,
    }


def top_n_por_categoria(df_palabras: pd.DataFrame, categoria: str, n: int = 10) -> pd.DataFrame:
    """
    Devuelve las N palabras clave más mencionadas dentro de una categoría
    (ej: las 10 certificaciones más pedidas), como porcentaje del total de
    menciones en esa categoría.
    """
    subset = df_palabras[df_palabras["categoria"] == categoria]
    total = len(subset)
    conteo = subset["valor"].value_counts().head(n).reset_index()
    conteo.columns = ["valor", "menciones"]
    conteo["porcentaje"] = (conteo["menciones"] / total * 100).round(1) if total > 0 else 0.0
    return conteo


def avisos_por_ubicacion(df_avisos: pd.DataFrame, n: int = 8) -> pd.DataFrame:
    """
    Devuelve las N ubicaciones con más avisos publicados, como porcentaje
    del total de avisos.
    """
    total = len(df_avisos)
    conteo = df_avisos["ubicacion"].value_counts().head(n).reset_index()
    conteo.columns = ["ubicacion", "avisos"]
    conteo["porcentaje"] = (conteo["avisos"] / total * 100).round(1) if total > 0 else 0.0
    return conteo


def top_temas(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """
    Cuenta cuántas veces aparece cada tema en una tabla ya clasificada por
    la IA (columna "tema"), como porcentaje del total de filas clasificadas.
    Devuelve un DataFrame vacío si la columna no existe todavía o no tiene
    datos (es decir, si aún no se corrió nlp/clasificar_con_ia.py).
    """
    if "tema" not in df.columns:
        return pd.DataFrame(columns=["valor", "menciones", "porcentaje"])

    temas = df["tema"].dropna()
    total = len(temas)
    conteo = temas.value_counts().head(top_n).reset_index()
    conteo.columns = ["valor", "menciones"]
    conteo["porcentaje"] = (conteo["menciones"] / total * 100).round(1) if total > 0 else 0.0
    return conteo


def _normalizar_palabra(palabra: str) -> str:
    """
    Pasa una palabra a minúsculas y le quita tildes, para que "capacitación"
    y "capacitacion" cuenten como la misma palabra en el ranking.
    """
    palabra = palabra.lower()
    palabra = unicodedata.normalize("NFKD", palabra)
    return "".join(c for c in palabra if not unicodedata.combining(c))


def distribucion_categorias(df_palabras: pd.DataFrame, categorias: dict[str, str]) -> pd.DataFrame:
    """
    Cuenta cuántas menciones tiene cada categoría de palabra clave (ej:
    certificaciones, software, cursos...) como porcentaje del total de
    menciones entre esas categorías. Pensado para un gráfico radar que
    compare el peso relativo de cada una en un solo vistazo.

    `categorias` mapea la etiqueta a mostrar -> el valor de la columna
    "categoria" en la tabla palabras_clave (ej: {"Software": "software"}).
    """
    conteos = {
        etiqueta: int((df_palabras["categoria"] == columna).sum())
        for etiqueta, columna in categorias.items()
    }
    total = sum(conteos.values())
    filas = [
        {"categoria": etiqueta, "porcentaje": round(conteo / total * 100, 1) if total > 0 else 0.0}
        for etiqueta, conteo in conteos.items()
    ]
    return pd.DataFrame(filas)


def top_palabras_en_textos(textos: list[str], top_n: int = 12, longitud_minima: int = 4) -> pd.DataFrame:
    """
    Cuenta las palabras más frecuentes dentro de una lista de textos libres
    (ej: todas las funciones o todos los requisitos detectados), ignorando
    palabras de relleno (stopwords) y palabras muy cortas.

    Esto permite obtener un ranking tipo "top 10" a partir de texto con
    redacción muy variada, sin necesitar que las frases se repitan literalmente.
    """
    contador = Counter()

    for texto in textos:
        palabras_encontradas = re.findall(r"[a-záéíóúñA-ZÁÉÍÓÚÑ]+", texto)
        for palabra in palabras_encontradas:
            palabra_normalizada = _normalizar_palabra(palabra)
            if len(palabra_normalizada) < longitud_minima:
                continue
            if palabra_normalizada in STOPWORDS_ES:
                continue
            contador[palabra_normalizada] += 1

    mas_comunes = contador.most_common(top_n)
    df = pd.DataFrame(mas_comunes, columns=["valor", "menciones"])

    if len(df) > 0:
        df["valor"] = df["valor"].str.capitalize()

    return df
