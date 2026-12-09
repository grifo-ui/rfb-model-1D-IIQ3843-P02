"""
P02 — Figuras 1–3 y Tabla 1 a partir de resultados/p02_resultados.json
======================================================================
No corre simulaciones: solo lee lo que guardó src/pseudo2d.py.

    python src/figuras_p02.py                 # Fig. 1 con el mayor Ny disponible
    python src/figuras_p02.py --Ny_fig1 4

Salidas:
    figures/p02_fig1_perfiles.(png|pdf)       i(y) y c_V5(y) con Ny segmentos, tres caudales
    figures/p02_fig2_convergencia.(png|pdf)   |I_total| vs. Ny, tres caudales
    figures/p02_fig3_desviacion.(png|pdf)     desviación respecto de Ny = 1 vs. caudal (φ bajo cada caudal)
    resultados/p02_tabla1.csv y .md           Tabla 1: Ny, I_total, errores de Faraday, conversión, φ
    resultados/p02_segmentos.csv              detalle por segmento de todos los casos
"""
import argparse
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter, FixedLocator  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
ARCHIVO = RAIZ / "resultados" / "p02_resultados.json"
FIG = RAIZ / "figures"
RES = RAIZ / "resultados"
H_MM = 50.0  # altura del canal [mm]

# Paleta categórica de referencia (slots 1–3, validados entre todos los pares): un color fijo por caudal.
COLOR_Q = {22.5: "#2a78d6", 45.0: "#eb6834", 90.0: "#1baf7a"}
# Ny es ordinal: rampa secuencial de un solo tono (violeta), de claro a oscuro.
COLOR_NY = {2: "#c9c2f5", 4: "#9d91ea", 8: "#6a5bd6", 16: "#3d2e96"}
TINTA, TINTA_2, GRILLA = "#0b0b0b", "#52514e", "#e6e5e1"

plt.rcParams.update({
    "font.size": 10, "axes.labelsize": 10, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "axes.edgecolor": TINTA_2, "axes.labelcolor": TINTA, "xtick.color": TINTA_2,
    "ytick.color": TINTA_2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRILLA, "grid.linewidth": 0.8,
    "legend.frameon": False, "legend.fontsize": 9, "savefig.bbox": "tight", "lines.linewidth": 2,
})


def coma(fmt):
    """Formateador de ejes con coma decimal."""
    return FuncFormatter(lambda v, _: format(v, fmt).replace(".", ","))


def num(v, fmt):
    return format(v, fmt).replace(".", ",")


def cargar():
    datos = json.loads(ARCHIVO.read_text(encoding="utf8"))
    casos = {(r["Q_ml_min"], r["Ny"]): r for r in datos.values()}
    caudales = sorted({q for q, _ in casos})
    nys = sorted({n for _, n in casos})
    return casos, caudales, nys


def desviacion(casos, Q, Ny):
    I1 = casos[(Q, 1)]["I_total"]
    return (casos[(Q, Ny)]["I_total"] - I1) / I1 * 100 + 0.0   # + 0.0 evita "-0,00"


def guardar_fig(fig, nombre):
    FIG.mkdir(exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(FIG / f"{nombre}.{ext}", dpi=200)
    plt.close(fig)


# ----------------------------------------------------------------------------------------
def fig1(casos, caudales, Ny):
    """i(y) y c_V5(y) con Ny segmentos; la línea fina horizontal es el modelo 1D (Ny = 1)."""
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.7, 5.6), sharex=True,
                                 gridspec_kw={"hspace": 0.12})
    for Q in caudales:
        if (Q, Ny) not in casos:
            continue
        col = COLOR_Q[Q]
        segs = casos[(Q, Ny)]["segmentos"]
        bordes = [k * H_MM / Ny for k in range(Ny + 1)]
        # Corriente: escalones (cada segmento tiene una sola i); se grafica -i (descarga > 0)
        i_mag = [-s["i"] for s in segs]
        a1.stairs(i_mag, bordes, color=col, linewidth=2, baseline=None)
        i1 = -casos[(Q, 1)]["i_media"]
        a1.hlines(i1, 0, H_MM, color=col, linewidth=1, alpha=0.55)
        a1.text(H_MM + 0.8, i_mag[-1], f"{num(Q, 'g')} ml/min", color=TINTA, va="center", fontsize=9)
        # Concentración: entrada (y = 0) y salida mezclada de cada segmento (y = borde superior)
        c5 = [segs[0]["c_entrada"][1]] + [s["c_mezcla"][1] for s in segs]
        a2.plot(bordes, c5, color=col, marker="o", markersize=4.5,
                markeredgecolor="white", markeredgewidth=1)
        a2.text(H_MM + 0.8, c5[-1], f"{num(Q, 'g')} ml/min", color=TINTA, va="center", fontsize=9)

    a1.set_ylabel("−i  [A/m²]  (descarga)")
    a1.yaxis.set_major_formatter(coma(".0f"))
    a1.text(0.0, 1.03, f"Escalones gruesos: Ny = {Ny} segmentos.   Líneas finas: modelo 1D (Ny = 1).",
            transform=a1.transAxes, color=TINTA_2, fontsize=8.5, ha="left", va="bottom")
    lo, hi = a1.get_ylim()
    a1.set_ylim(lo - 0.06 * (hi - lo), hi)
    a2.set_ylabel("c_V5 de salida  [mol/m³]")
    a2.set_xlabel("Posición a lo largo del canal, y  [mm]   (0 = entrada, 50 = salida)")
    a2.yaxis.set_major_formatter(coma(".0f"))
    a2.set_xlim(0, H_MM)
    guardar_fig(fig, "p02_fig1_perfiles")


def fig2(casos, caudales, nys):
    """|I_total| vs. Ny (escala log2); el cambio relativo del último paso se anota a la derecha."""
    fig, ax = plt.subplots(figsize=(6.0, 3.9))
    for Q in caudales:
        ns = [n for n in nys if (Q, n) in casos]
        I = [-casos[(Q, n)]["I_total"] for n in ns]
        ax.plot(ns, I, color=COLOR_Q[Q], marker="o", markersize=6,
                markeredgecolor="white", markeredgewidth=1.2)
        paso = (I[-1] - I[-2]) / I[-2] * 100
        ax.text(ns[-1] * 1.12, I[-1], f"{num(Q, 'g')} ml/min\n(+{num(paso, '.2f')} % de Ny = {ns[-2]} a {ns[-1]})",
                color=TINTA, va="center", fontsize=8.5)
    ax.set_xscale("log", base=2)
    ax.xaxis.set_major_locator(FixedLocator(nys))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    ax.set_xlim(nys[0] / 1.15, nys[-1] * 3.4)
    ax.spines["bottom"].set_bounds(nys[0], nys[-1])
    ax.set_xlabel("Número de segmentos, Ny")
    ax.set_ylabel("|I_total|  [A]")
    ax.yaxis.set_major_formatter(coma(".2f"))
    guardar_fig(fig, "p02_fig2_convergencia")


def fig3(casos, caudales, nys):
    """Desviación de I_total respecto de Ny = 1 vs. caudal, una serie por Ny; φ bajo cada caudal."""
    fig, ax = plt.subplots(figsize=(6.0, 3.9))
    for Ny in [n for n in nys if n > 1]:
        qs = [Q for Q in caudales if (Q, Ny) in casos]
        d = [desviacion(casos, Q, Ny) for Q in qs]
        ax.plot(qs, d, color=COLOR_NY[Ny], marker="o", markersize=6,
                markeredgecolor="white", markeredgewidth=1.2)
        ax.text(qs[0] / 1.07, d[0], f"Ny = {Ny}", color=TINTA, va="center", ha="right", fontsize=9)
        if Ny == max(nys):  # rótulos de valor solo en la serie más fina
            for q, v in zip(qs, d):
                ax.annotate(f"{num(v, '.1f')} %", (q, v), textcoords="offset points",
                            xytext=(0, 7), ha="center", fontsize=8.5, color=TINTA)
    ax.set_xscale("log", base=2)
    ax.xaxis.set_major_locator(FixedLocator(caudales))
    phi = {Q: casos[(Q, 1)]["fraccion_sin_penetrar"] for Q in caudales}
    ax.xaxis.set_major_formatter(FuncFormatter(
        lambda v, _: f"{num(v, 'g')}\nφ = {num(phi[v], '.3f')}" if v in phi else ""))
    ax.xaxis.set_minor_formatter(FuncFormatter(lambda v, _: ""))
    ax.set_xlim(caudales[0] / 1.6, caudales[-1] * 1.2)
    ax.spines["bottom"].set_bounds(caudales[0], caudales[-1])
    ax.set_ylim(0, None)
    ax.set_xlabel("Caudal de catolito, Q  [ml/min]   (φ = fracción que no entra al fieltro)")
    ax.set_ylabel("(I_total,Ny − I_total,1) / I_total,1  [%]")
    ax.yaxis.set_major_formatter(coma(".0f"))
    guardar_fig(fig, "p02_fig3_desviacion")


# ----------------------------------------------------------------------------------------
def tablas(casos):
    cols = ["Q [ml/min]", "Ny", "I_total [A]", "i media [A/m2]", "Desviacion vs Ny=1 [%]",
            "Conversion V(V) [%]", "Error Faraday max. segmento [%]", "Error Faraday total [%]", "phi [-]"]
    filas = []
    for (Q, Ny), r in sorted(casos.items()):
        filas.append([Q, Ny, r["I_total"], r["i_media"], desviacion(casos, Q, Ny),
                      r["conversion_V5"] * 100, r["error_faraday_max_segmento"] * 100,
                      r["error_faraday_total"] * 100, r["fraccion_sin_penetrar"]])
    RES.mkdir(exist_ok=True)
    with open(RES / "p02_tabla1.csv", "w", newline="", encoding="utf8") as f:
        w = csv.writer(f); w.writerow(cols); w.writerows(filas)

    fmt = ["g", "d", ".4f", ".1f", ".2f", ".2f", ".3f", ".3f", ".3f"]
    md = ["| Q [ml/min] | Ny | I_total [A] | i media [A/m²] | Desviación vs. Ny = 1 [%] | "
          "Conversión V(V) [%] | Error Faraday máx. segmento [%] | Error Faraday total [%] | φ |",
          "|" + "---|" * len(cols)]
    for fila in filas:
        md.append("| " + " | ".join(num(v, f) for v, f in zip(fila, fmt)) + " |")
    (RES / "p02_tabla1.md").write_text("\n".join(md) + "\n", encoding="utf8")

    with open(RES / "p02_segmentos.csv", "w", newline="", encoding="utf8") as f:
        w = csv.writer(f)
        w.writerow(["Q [ml/min]", "Ny", "j", "y centro [mm]", "i [A/m2]", "c_V5 entrada [mol/m3]",
                    "c_V5 fieltro [mol/m3]", "c_V5 salida mezclada [mol/m3]", "Error Faraday [%]"])
        for (Q, Ny), r in sorted(casos.items()):
            for s in r["segmentos"]:
                w.writerow([Q, Ny, s["j"] + 1, round(s["y_centro_mm"], 3), round(s["i"], 3),
                            round(s["c_entrada"][1], 4), round(s["c_fieltro"][1], 4),
                            round(s["c_mezcla"][1], 4), round(s["error_faraday"] * 100, 5)])
    return "\n".join(md)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--Ny_fig1", type=int, default=None, help="Ny de la Fig. 1 (por defecto, el mayor disponible)")
    args = ap.parse_args()
    casos, caudales, nys = cargar()
    faltan = [(Q, n) for Q in caudales for n in nys if (Q, n) not in casos]
    if faltan:
        print("Aviso: faltan casos en el JSON:", faltan)
    fig1(casos, caudales, args.Ny_fig1 or max(nys))
    fig2(casos, caudales, nys)
    fig3(casos, caudales, nys)
    print(tablas(casos))
    print(f"\nFiguras en {FIG}\nTablas en {RES}")
