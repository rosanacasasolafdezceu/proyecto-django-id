from django.shortcuts import render
from .sqlUtil import (
    consulta_indicadores,
    consulta_relacion_gasto_investigadores,
    consulta_inversion_innovacion,
    consulta_inversion_publica_privada,
    consulta_personal_id,
    consulta_lista_paises,
    consulta_evolucion_inversion_privada,
    consulta_media_europea
)

import pandas as pd

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import io
import base64


def home(request):
    """Muestra la página principal de la aplicación."""
    return render(request, 'home.html')


def indicadores(request):
    """Muestra los países que más invierten en I+D según el año seleccionado."""

    anios = list(range(2015, 2025))

    anio_seleccionado = request.GET.get("anio", "2024")

    try:
        anio_seleccionado = int(anio_seleccionado)
    except ValueError:
        anio_seleccionado = 2024

    datos = consulta_indicadores(anio_seleccionado)

    df1 = pd.DataFrame(datos, columns=['nombre_pais', 'inversion_total'])
    df_graf = df1.sort_values("inversion_total", ascending=True)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(df_graf["nombre_pais"], df_graf["inversion_total"])

    ax.set_xlabel("Inversión total en I+D (% del PIB)")
    ax.set_ylabel("País")
    ax.set_title(f"Países que más invierten en I+D en {anio_seleccionado}")

    fig.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format='png')
    buffer.seek(0)

    grafico = base64.b64encode(buffer.getvalue()).decode('utf-8')

    buffer.close()
    plt.close(fig)

    texto = f"""
    Este gráfico muestra los diez países con mayor inversión total en I+D en {anio_seleccionado}.
    La inversión total se calcula sumando la inversión pública y la inversión privada en I+D.
    Ambas variables están expresadas como porcentaje del PIB, por lo que los valores pueden
    compararse directamente entre países.
    """

    return render(request, 'indicadores.html', {
        'datos': datos,
        'grafico': grafico,
        'texto': texto,
        'anios': anios,
        'anio_seleccionado': anio_seleccionado
    })


def relacion_gasto_investigadores(request):
    """Analiza la relación entre inversión en I+D y personal investigador por año."""

    anios = list(range(2015, 2025))

    anio_seleccionado = request.GET.get("anio", "2024")

    try:
        anio_seleccionado = int(anio_seleccionado)
    except ValueError:
        anio_seleccionado = 2024

    datos = consulta_relacion_gasto_investigadores(anio_seleccionado)

    filas = []
    paises = []
    gastos = []
    personal = []

    for fila in datos:
        filas.append({
            "pais": fila[0],
            "gasto": float(fila[1]),
            "personal": float(fila[2])
        })

        paises.append(fila[0])
        gastos.append(float(fila[1]))
        personal.append(float(fila[2]))

    contexto = {
        "filas": filas,
        "paises": paises,
        "gastos": gastos,
        "personal": personal,
        "anios": anios,
        "anio_seleccionado": anio_seleccionado,
    }

    return render(request, "relacion.html", contexto)


def inversion_innovacion(request):
    """Compara la inversión total en I+D con el nivel de innovación por año."""

    anios = list(range(2015, 2025))

    anio_seleccionado = request.GET.get("anio", "2024")

    try:
        anio_seleccionado = int(anio_seleccionado)
    except ValueError:
        anio_seleccionado = 2024

    datos = consulta_inversion_innovacion(anio_seleccionado)

    filas = []
    paises = []
    inversion = []
    innovacion = []

    for fila in datos:
        filas.append({
            "pais": fila[0],
            "inversion": float(fila[1]),
            "innovacion": float(fila[2])
        })

        paises.append(fila[0])
        inversion.append(float(fila[1]))
        innovacion.append(float(fila[2]))

    contexto = {
        "filas": filas,
        "paises": paises,
        "inversion": inversion,
        "innovacion": innovacion,
        "anios": anios,
        "anio_seleccionado": anio_seleccionado,
    }

    return render(request, "inversion_innovacion.html", contexto)


def inversion_publica_privada(request):
    """Compara la inversión privada y pública en I+D por país y año."""

    anios = list(range(2015, 2025))

    anio_seleccionado = request.GET.get("anio", "2024")

    try:
        anio_seleccionado = int(anio_seleccionado)
    except ValueError:
        anio_seleccionado = 2024

    datos = consulta_inversion_publica_privada(anio_seleccionado)

    filas = []
    paises = []
    empresarial = []
    publica = []

    for fila in datos:
        diferencia = float(fila[1]) - float(fila[2])

        filas.append({
            "pais": fila[0],
            "empresarial": float(fila[1]),
            "publica": float(fila[2]),
            "diferencia": diferencia
        })

        paises.append(fila[0])
        empresarial.append(float(fila[1]))
        publica.append(float(fila[2]))

    contexto = {
        "filas": filas,
        "paises": paises,
        "empresarial": empresarial,
        "publica": publica,
        "anios": anios,
        "anio_seleccionado": anio_seleccionado,
    }

    return render(request, "inversion_publica_privada.html", contexto)


def personal_id(request):
    """Muestra los países con más personal dedicado a I+D por año."""

    anios = list(range(2015, 2025))

    anio_seleccionado = request.GET.get("anio", "2024")

    try:
        anio_seleccionado = int(anio_seleccionado)
    except ValueError:
        anio_seleccionado = 2024

    datos = consulta_personal_id(anio_seleccionado)

    filas = []
    paises = []
    personal = []

    for fila in datos:
        filas.append({
            "pais": fila[0],
            "personal": float(fila[1])
        })

        paises.append(fila[0])
        personal.append(float(fila[1]))

    contexto = {
        "filas": filas,
        "paises": paises,
        "personal": personal,
        "anios": anios,
        "anio_seleccionado": anio_seleccionado,
    }

    return render(request, "personal_id.html", contexto)


def evolucion_inversion_privada(request):
    """Muestra la evolución de la inversión privada en I+D de un país seleccionado."""

    paises_bd = consulta_lista_paises()
    paises = [fila[0] for fila in paises_bd]

    pais_seleccionado = request.GET.get("pais", "Spain")

    datos = consulta_evolucion_inversion_privada(pais_seleccionado)
    media_europea = consulta_media_europea()

    filas = []

    anios = []
    valores_pais = []

    for fila in datos:
        filas.append({
            "anio": fila[0],
            "valor": float(fila[1])
        })

        anios.append(fila[0])
        valores_pais.append(float(fila[1]))

    diccionario_media = {}

    for fila in media_europea:
        diccionario_media[fila[0]] = float(fila[1])

    valores_media = []

    for anio in anios:
        valores_media.append(diccionario_media.get(anio))

    grafico = None

    if len(anios) > 0:

        fig, ax = plt.subplots(figsize=(10, 6))

        ax.plot(
            anios,
            valores_pais,
            marker='o',
            linewidth=2,
            label=pais_seleccionado
        )

        ax.plot(
            anios,
            valores_media,
            marker='o',
            linestyle='--',
            linewidth=2,
            label='Media europea'
        )

        ax.set_xlabel("Año")
        ax.set_ylabel("Inversión privada en I+D")
        ax.set_title("Evolución de la inversión privada en I+D")

        ax.legend()
        ax.grid(True, alpha=0.3)

        fig.tight_layout()

        buffer = io.BytesIO()
        fig.savefig(buffer, format='png')
        buffer.seek(0)

        grafico = base64.b64encode(buffer.getvalue()).decode('utf-8')

        buffer.close()
        plt.close(fig)

    contexto = {
        "paises": paises,
        "pais_seleccionado": pais_seleccionado,
        "filas": filas,
        "grafico": grafico,
    }

    return render(request, "evolucion_inversion_privada.html", contexto)