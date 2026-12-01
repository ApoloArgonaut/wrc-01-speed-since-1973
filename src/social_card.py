"""Genera la tarjeta social del proyecto, 1280x640.

Pensada para el social preview de GitHub, para LinkedIn y para el post de
presentación. Prioriza que las cifras se lean a tamaño de miniatura en un móvil:
tipografía grande, contraste alto, y la serie temporal solo como textura de fondo
para no competir con los números.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle

ANCHO_PX, ALTO_PX, DPI = 1280, 640, 100

FONDO = "#0d1117"
TEXTO = "#f0f6fc"
APAGADO = "#8b949e"
ACENTO = "#f78166"
LINEA = "#30363d"


def _serie(anio: int) -> pd.DataFrame:
    ruta = Path("data/rallys.csv")
    d = pd.read_csv(ruta)
    d["vel"] = d.distancia_tramos_km / (d.tiempo_s / 3600)
    d = d[d.distancia_tramos_km.between(50, 1200) & d.vel.between(40, 160)]
    return d


def tarjeta(salida: Path = Path("reports/figures/social-card.png")) -> Path:
    d = _serie(2026)
    por_anio = d.groupby("anio")["vel"].mean()

    fig = plt.figure(figsize=(ANCHO_PX / DPI, ALTO_PX / DPI), dpi=DPI)
    fig.patch.set_facecolor(FONDO)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor(FONDO)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # --- textura de fondo: la serie temporal, muy tenue, en la mitad derecha ---
    ax2 = fig.add_axes([0.50, 0.10, 0.46, 0.62])
    ax2.set_facecolor("none")
    xs = por_anio.index.to_numpy()
    ys = por_anio.to_numpy()
    ax2.plot(xs, ys, color=ACENTO, lw=2.2, alpha=0.28)
    ax2.fill_between(xs, ys.min() - 4, ys, color=ACENTO, alpha=0.07)
    ax2.set_xlim(xs.min(), xs.max())
    ax2.set_ylim(ys.min() - 4, ys.max() + 4)
    ax2.axis("off")

    # --- barra de acento a la izquierda ---
    ax.add_patch(Rectangle((0.055, 0.19), 0.006, 0.62,
                           facecolor=ACENTO, edgecolor="none"))

    # --- cabecera ---
    ax.text(0.085, 0.855, "WORLD RALLY CHAMPIONSHIP", color=APAGADO,
            fontsize=15, family="DejaVu Sans", weight="bold", alpha=0.95)
    ax.text(0.085, 0.755, "50 años\nmás rápido", color=TEXTO,
            fontsize=52, family="DejaVu Sans", weight="bold",
            linespacing=1.05, va="top")

    # --- las dos cifras ---
    ax.text(0.085, 0.455, "+19.9", color=ACENTO, fontsize=44,
            family="DejaVu Sans", weight="bold", va="center")
    ax.text(0.262, 0.472, "km/h", color=APAGADO, fontsize=17,
            family="DejaVu Sans", va="center")
    ax.text(0.085, 0.385, "crudo, 1973 → 2026", color=APAGADO,
            fontsize=15, family="DejaVu Sans")

    ax.text(0.085, 0.265, "+16.5", color=TEXTO, fontsize=44,
            family="DejaVu Sans", weight="bold", va="center")
    ax.text(0.262, 0.282, "km/h", color=APAGADO, fontsize=17,
            family="DejaVu Sans", va="center")
    ax.text(0.085, 0.195, "controlando por la longitud del recorrido",
            color=APAGADO, fontsize=15, family="DejaVu Sans")

    # --- pie ---
    ax.plot([0.055, 0.945], [0.135, 0.135], color=LINEA, lw=1)
    ax.text(0.055, 0.085, "633 rallys  ·  1973–2026  ·  datos abiertos",
            color=APAGADO, fontsize=16, family="DejaVu Sans")
    ax.text(0.945, 0.085, "github.com/ApoloArgonaut", color=APAGADO,
            fontsize=15, family="DejaVu Sans", ha="right", alpha=0.85)

    salida.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(salida, dpi=DPI, facecolor=FONDO)
    plt.close(fig)
    return salida


if __name__ == "__main__":
    ruta = tarjeta()
    from PIL import Image
    im = Image.open(ruta)
    print(f"  {ruta}  {im.size[0]}x{im.size[1]}  {ruta.stat().st_size // 1024} KB")
