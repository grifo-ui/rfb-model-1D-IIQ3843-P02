"""
P02 — Operación a corriente fija: diferencia de voltaje entre el modelo pseudo-2D y el 1D
=======================================================================================
El barrido de src/pseudo2d.py compara corrientes a voltaje fijo (1,05 V). El modelo base se
valida en voltaje (Barros et al.: RMSE de 6,6 a 66 mV, APE de 0,51 a 4,05 %), así que aquí la
comparación se hace en voltaje:

  1. Corriente objetivo: la del modelo 1D (Ny = 1) a 1,05 V, para cada caudal
     (se lee de resultados/p02_resultados.json).
  2. Para el pseudo-2D con Ny segmentos se busca con brentq el voltaje V tal que
     I_total(V) = I_objetivo. Cada evaluación es una corrida completa de correr_celda.
  3. ΔV = V_pseudo2D − V_1D. En descarga, ΔV > 0 significa que el modelo 1D subestima el
     voltaje de celda (y la potencia, P = V·I) a la misma corriente.

Uso (desde la raíz del repositorio; requiere haber corrido antes src/pseudo2d.py):

    python src/corriente_fija.py                      # Ny = 8 y 16; Q = 22,5, 45 y 90 ml/min
    python src/corriente_fija.py --Ny 8 --Q 45        # un subconjunto
    python src/corriente_fija.py --solo_tabla         # rehace tabla y figura sin simular

Cada evaluación se guarda apenas termina en resultados/p02_corriente_fija.json: si la corrida
se interrumpe, al relanzarla se reutilizan los voltajes ya calculados.

Salidas:
    resultados/p02_corriente_fija.json    evaluaciones I(V) y solución de cada caso
    resultados/p02_corriente_fija.md      tabla de resultados
    figures/p02_fig4_corriente_fija.(png|pdf)
"""
import argparse
import json
import sys
import time
import warnings
from pathlib import Path

from scipy.optimize import brentq

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
warnings.filterwarnings("ignore", category=RuntimeWarning)
from pseudo2d import correr_celda, V_BASE, ARCHIVO as BARRIDO  # noqa: E402

ARCHIVO = RAIZ / "resultados" / "p02_corriente_fija.json"
TABLA = RAIZ / "resultados" / "p02_corriente_fija.md"

A_CELDA = 0.05 * 0.05          # [m2] área geométrica del fieltro (5 cm × 5 cm)
PENDIENTE = 12800.0 * A_CELDA  # [A/V] estimación de dI/dV cerca de 1,05 V; solo para acotar la búsqueda
XTOL = 1e-5                    # [V] tolerancia de brentq (0,01 mV)
RMSE_VALIDACION = (6.6, 66.1)  # [mV] error de validación del voltaje del modelo base (Barros et al.)


# ----------------------------------------------------------------------------------------
# Almacenamiento de las evaluaciones I(V)
def cargar():
    return json.loads(ARCHIVO.read_text(encoding="utf8")) if ARCHIVO.exists() else {}


def guardar(datos):
    ARCHIVO.parent.mkdir(exist_ok=True)
    ARCHIVO.write_text(json.dumps(datos, indent=1, ensure_ascii=False), encoding="utf8")


def clave(Q, Ny):
    return f"Q={Q:g}|Ny={Ny}"


def barrido():
    """Resultados a 1,05 V del barrido principal (src/pseudo2d.py)."""
    return {(r["Q_ml_min"], r["Ny"]): r for r in json.loads(BARRIDO.read_text(encoding="utf8")).values()}


# ----------------------------------------------------------------------------------------
def resolver(Q, Ny, datos, casos, t_final=200.0):
    """Busca V tal que I_total(V; Ny) = I_total(1,05 V; Ny = 1) al caudal Q."""
    I_obj = casos[(Q, 1)]["I_total"]                     # [A] (< 0 en descarga)
    caso = datos.setdefault(clave(Q, Ny), {"Q_ml_min": Q, "Ny": Ny, "I_objetivo": I_obj,
                                           "V_1D": V_BASE, "evaluaciones": {}})
    ev = caso["evaluaciones"]                            # {"V": I_total}
    if (Q, Ny) in casos and f"{V_BASE:.6f}" not in ev:   # el punto a 1,05 V ya está corrido
        ev[f"{V_BASE:.6f}"] = casos[(Q, Ny)]["I_total"]

    def I_de(V):
        k = f"{V:.6f}"
        if k not in ev:
            t0 = time.time()
            r = correr_celda(Ny, Q, V, t_final=t_final, verbose=False)
            ev[k] = r["I_total"]
            caso["ultima_solucion"] = {"V": V, "I_total": r["I_total"], "c_salida": r["c_salida"],
                                       "error_faraday_total": r["error_faraday_total"],
                                       "i_segmentos": [s["i"] for s in r["segmentos"]]}
            guardar(datos)
            print(f"    Q = {Q:g} ml/min, Ny = {Ny}: V = {V:.5f} V -> I = {r['I_total']:.5f} A "
                  f"(objetivo {I_obj:.5f} A; {time.time() - t0:.0f} s)", flush=True)
        return ev[k]

    f = lambda V: I_de(V) - I_obj                       # creciente en V (|I| baja hacia el OCV)

    # Acotar la raíz: en V_BASE el pseudo-2D entrega más corriente que el 1D (f < 0)
    a = V_BASE
    fa = f(a)
    paso = max(-fa / PENDIENTE, 1e-3)
    b = a + 1.3 * paso
    while f(b) < 0:
        a, b = b, b + paso
    V = brentq(f, a, b, xtol=XTOL)
    I_final = I_de(V)
    caso.update({"V_pseudo2D": V, "I_final": I_final, "dV_mV": (V - V_BASE) * 1e3,
                 "dV_rel_pct": (V - V_BASE) / V_BASE * 100,
                 "error_corriente_rel": abs(I_final - I_obj) / abs(I_obj)})
    guardar(datos)
    return caso


# ----------------------------------------------------------------------------------------
def num(v, f):
    return format(v, f).replace(".", ",")


def tabla(datos):
    filas = sorted((c for c in datos.values() if "V_pseudo2D" in c), key=lambda c: (c["Ny"], c["Q_ml_min"]))
    md = ["| Q [ml/min] | Ny | I objetivo [A] | V 1D [V] | V pseudo-2D [V] | ΔV [mV] | ΔV/V [%] | "
          "Evaluaciones |",
          "|---|---|---|---|---|---|---|---|"]
    for c in filas:
        md.append(f"| {num(c['Q_ml_min'], 'g')} | {c['Ny']} | {num(-c['I_objetivo'], '.4f')} | "
                  f"{num(c['V_1D'], '.4f')} | {num(c['V_pseudo2D'], '.4f')} | {num(c['dV_mV'], '.2f')} | "
                  f"{num(c['dV_rel_pct'], '.2f')} | {len(c['evaluaciones'])} |")
    md += ["", "Corriente objetivo: la del modelo 1D (Ny = 1) a 1,05 V (descarga; se muestra |I|). "
           "SOC de entrada 0,5; 32 °C. ΔV = V_pseudo-2D − V_1D a la misma corriente.",
           f"Error de validación del voltaje del modelo base (Barros et al.): RMSE de "
           f"{num(RMSE_VALIDACION[0], '.1f')} a {num(RMSE_VALIDACION[1], '.1f')} mV; APE de 0,51 a 4,05 %."]
    TABLA.write_text("\n".join(md) + "\n", encoding="utf8")
    print("\n".join(md))


def figura(datos):
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FixedLocator, FuncFormatter
    from figuras_p02 import COLOR_NY, TINTA, TINTA_2, coma, guardar_fig  # mismo estilo que Fig. 1–3

    casos = [c for c in datos.values() if "V_pseudo2D" in c]
    if not casos:
        return
    caudales = sorted({c["Q_ml_min"] for c in casos})
    nys = sorted({c["Ny"] for c in casos})
    fig, ax = plt.subplots(figsize=(6.0, 3.9))
    # Referencia: el menor error de validación del voltaje del modelo base
    ax.plot([caudales[0], caudales[-1]], [RMSE_VALIDACION[0]] * 2, color=TINTA_2, lw=1.2, ls="--")
    ax.text(caudales[-1] * 1.08, RMSE_VALIDACION[0],
            f"RMSE mínimo de validación\ndel modelo base ({num(RMSE_VALIDACION[0], '.1f')} mV)",
            color=TINTA_2, fontsize=8.5, va="center", ha="left")
    for Ny in nys:
        cs = sorted((c for c in casos if c["Ny"] == Ny), key=lambda c: c["Q_ml_min"])
        qs, dv = [c["Q_ml_min"] for c in cs], [c["dV_mV"] for c in cs]
        ax.plot(qs, dv, color=COLOR_NY.get(Ny, TINTA), marker="o", markersize=6,
                markeredgecolor="white", markeredgewidth=1.2)
        ax.text(qs[0] / 1.07, dv[0], f"Ny = {Ny}", color=TINTA, va="center", ha="right", fontsize=9)
        if Ny == max(nys):
            for q, v in zip(qs, dv):
                ax.annotate(f"{num(v, '.1f')} mV", (q, v), textcoords="offset points", xytext=(5, 6),
                            ha="left", va="bottom", fontsize=8.5, color=TINTA)
    ax.set_xscale("log", base=2)
    ax.xaxis.set_major_locator(FixedLocator(caudales))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v, "g")))
    ax.xaxis.set_minor_formatter(FuncFormatter(lambda v, _: ""))
    ax.set_xlim(caudales[0] / 1.6, caudales[-1] * 1.9)
    ax.spines["bottom"].set_bounds(caudales[0], caudales[-1])
    ax.set_ylim(0, max(RMSE_VALIDACION[0], max(c["dV_mV"] for c in casos)) * 1.25)
    ax.set_xlabel("Caudal de catolito, Q  [ml/min]")
    ax.set_ylabel("V_pseudo-2D − V_1D  [mV]")
    ax.yaxis.set_major_formatter(coma(".0f"))
    guardar_fig(fig, "p02_fig4_corriente_fija")


# ----------------------------------------------------------------------------------------
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--Ny", type=int, nargs="+", default=[8, 16])
    ap.add_argument("--Q", type=float, nargs="+", default=[22.5, 45.0, 90.0], help="caudal [ml/min]")
    ap.add_argument("--t_final", type=float, default=200.0, help="tiempo por segmento [s]")
    ap.add_argument("--solo_tabla", action="store_true", help="no simula; rehace tabla y figura")
    args = ap.parse_args()

    datos = cargar()
    if not args.solo_tabla:
        casos = barrido()
        for Ny in args.Ny:
            for Q in args.Q:
                print(f"Q = {Q:g} ml/min, Ny = {Ny}", flush=True)
                c = resolver(Q, Ny, datos, casos, args.t_final)
                print(f"  -> V = {c['V_pseudo2D']:.5f} V; ΔV = {c['dV_mV']:.2f} mV "
                      f"({len(c['evaluaciones'])} evaluaciones)", flush=True)
    tabla(datos)
    figura(datos)
    print(f"\nResultados en {ARCHIVO}")
