# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_express.csv en `ventas`
    #         Imprime shape, dtypes y las primeras filas.
    #         Pista: pd.read_csv("data/ventas_express.csv")
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_express.csv")
    print(ventas.shape)
    print(ventas.dtypes)
    print(ventas.head())

    # ------------------------------------------------------------------
    # TODO 2: tablas resumen por tienda y por tipo_dia
    #         Columnas: count, mean, median, std, min, max.
    #         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
    #         Pista: ventas.groupby("tienda")["ventas"].agg([...])
    # ------------------------------------------------------------------
    columnas = ["count", "mean", "median", "std", "min", "max"]
    resumen_tienda = (ventas.groupby("tienda")["ventas"].agg(columnas)
                      .sort_values("median", ascending=False).round(1))
    resumen_tipo = (ventas.groupby("tipo_dia")["ventas"].agg(columnas)
                    .sort_values("median", ascending=False).round(1))
    print(resumen_tienda)
    print(resumen_tipo)
    assert len(ventas) == 120
    assert (resumen_tienda["count"] == 30).all()
    assert resumen_tipo.loc["Laborable", "count"] == 80
    assert resumen_tipo.loc["Fin de semana", "count"] == 40

    # ------------------------------------------------------------------
    # TODO 3: gráfico de puntos por tienda
    #         - Ordena las tiendas por mediana descendente.
    #         - Un punto por observación: ax.scatter(x + jitter, ventas)
    #         - Jitter reproducible: rng = np.random.default_rng(7)
    #           jitter = rng.uniform(-0.16, 0.16, size=len(ventas))
    #         - Marca la mediana de cada tienda con un segmento dorado (ax.hlines).
    #         - Título, xlabel "Tienda", ylabel "Ventas diarias (USD)", ylim (0, 4000).
    #         - Leyenda con la mediana; guardar "puntos_ventas_tienda".
    # ------------------------------------------------------------------
    medianas = ventas.groupby("tienda")["ventas"].median().sort_values(ascending=False)
    orden = medianas.index.tolist()
    posicion = {tienda: i for i, tienda in enumerate(orden)}
    x = ventas["tienda"].map(posicion).to_numpy(dtype=float)
    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(x + jitter, ventas["ventas"], s=30, color=AZUL, alpha=0.65,
               edgecolor="white", linewidth=0.4)
    for i, tienda in enumerate(orden):
        ax.hlines(medianas[tienda], i - 0.25, i + 0.25, color=ORO, linewidth=2.5, zorder=3)
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda, piloto express (30 días)")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.legend(handles=[Line2D([], [], color=ORO, linewidth=2.5, label="Mediana")])
    guardar(fig, "puntos_ventas_tienda")

    # ------------------------------------------------------------------
    # TODO 4: los mismos puntos, coloreados por tipo_dia
    #         - Un color por tipo de día (AZUL laborable, ORO fin de semana).
    #         - Leyenda con el título "Tipo de día"; mismo orden de tiendas y mismo jitter.
    #         - Guardar "puntos_ventas_tipo_dia".
    # ------------------------------------------------------------------
    colores_tipo = {"Laborable": AZUL, "Fin de semana": ORO}
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(x + jitter, ventas["ventas"], s=30, c=ventas["tipo_dia"].map(colores_tipo),
               alpha=0.65, edgecolor="white", linewidth=0.4)
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda y tipo de día")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    marcas = [Line2D([], [], marker="o", linestyle="", color=c, label=t)
              for t, c in colores_tipo.items()]
    ax.legend(handles=marcas, title="Tipo de día")
    guardar(fig, "puntos_ventas_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 5: histogramas de 10 y 40 intervalos
    #         - Mismos límites en los dos: range=(ventas.min(), ventas.max()).
    #         - Título, xlabel "Ventas diarias (USD)", ylabel "Días", xlim (0, 4000).
    #         - Guardar "hist_bins10" y "hist_bins40".
    # ------------------------------------------------------------------
    valores = ventas["ventas"]
    limites = (valores.min(), valores.max())
    for bins in (10, 40):
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.hist(valores, bins=bins, range=limites, color=AZUL, edgecolor="white")
        ax.set_title(f"Distribución de ventas diarias ({bins} intervalos)")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_ylabel("Días")
        ax.set_xlim(0, 4000)
        guardar(fig, f"hist_bins{bins}")

    # ------------------------------------------------------------------
    # TODO 6: histograma elegido (20 intervalos) con media y mediana
    #         - ax.axvline para la media (línea sólida) y la mediana (discontinua).
    #         - Leyenda con los valores redondeados.
    #         - Guardar "hist_bins20".
    # ------------------------------------------------------------------
    media, mediana = valores.mean(), valores.median()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(valores, bins=20, range=limites, color=AZUL, edgecolor="white")
    ax.axvline(media, color=ORO, linewidth=1.8, label=f"Media: {media:,.0f} USD")
    ax.axvline(mediana, color="black", linewidth=1.8, linestyle="--",
               label=f"Mediana: {mediana:,.0f} USD")
    ax.set_title("Distribución de ventas diarias (20 intervalos)")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Días")
    ax.set_xlim(0, 4000)
    ax.legend(loc="upper right")
    guardar(fig, "hist_bins20")

    # ------------------------------------------------------------------
    # TODO 7: histograma por tipo de día (dos paneles)
    #         - fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    #         - Mismos bins (20) y el mismo range en los dos paneles.
    #         - Una línea vertical con la mediana de cada grupo.
    #         - Guardar "hist_por_tipo_dia".
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(12, 4), sharex=True, sharey=True)
    for ax, (grupo, color) in zip(axes, colores_tipo.items()):
        datos = ventas.loc[ventas["tipo_dia"] == grupo, "ventas"]
        ax.hist(datos, bins=20, range=limites, color=color, edgecolor="white")
        ax.axvline(datos.median(), color="black", linewidth=1.5, linestyle="--",
                   label=f"Mediana: {datos.median():,.0f} USD")
        ax.set_title(f"{grupo} (n = {len(datos)})")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.legend()
    axes[0].set_ylabel("Días")
    axes[0].set_xlim(0, 4000)
    fig.suptitle("Ventas diarias por tipo de día (20 intervalos)")
    guardar(fig, "hist_por_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 8: verificación final
    #         - Imprime los conteos por bin para 10, 20 y 40
    #           (np.histogram con el mismo range).
    #         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
    #         - Confirma que hay 6 gráficos en figuras/.
    # ------------------------------------------------------------------
    for bins in (10, 20, 40):
        conteos, _ = np.histogram(valores, bins=bins, range=limites)
        print(f"{bins} intervalos: {conteos.tolist()}")
    columnas_extremos = ["fecha", "tienda", "ventas"]
    print("3 más bajos:")
    print(ventas.nsmallest(3, "ventas")[columnas_extremos])
    print("3 más altos:")
    print(ventas.nlargest(3, "ventas")[columnas_extremos])
    nombres = ["puntos_ventas_tienda", "puntos_ventas_tipo_dia", "hist_bins10",
               "hist_bins40", "hist_bins20", "hist_por_tipo_dia"]
    assert all((SALIDA / f"{n}.png").exists() for n in nombres)
    print("Confirmado: 6 gráficos en figuras/")

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()