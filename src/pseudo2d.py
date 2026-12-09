"""
P02 — Modelo pseudo-2D de una HVRFB a lo largo del canal (segmentos en serie)
=============================================================================
Guía: docs/proyectos/P02_pseudo2D.md (versión 2, reducida)

El canal (altura H) se divide en Ny segmentos en serie. Cada segmento es el modelo 1D completo
(cátodo + membrana + ánodo) resuelto hasta estado cuasi-estacionario con `correr_segmento`
(tutoriales/P02_inicio.py). Todos los segmentos comparten el voltaje de celda V (colectores
equipotenciales) y la composición de salida mezclada del segmento j es la entrada del j+1.

    I_total = sum_j i_j * A_seg,     A_seg = W * H / Ny

Uso (desde la raíz del repositorio):

    python src/pseudo2d.py                         # barrido completo: Ny = 1, 2, 4, 8; Q = 22.5, 45, 90
    python src/pseudo2d.py --Ny 1 2 --Q 45         # un subconjunto
    python src/pseudo2d.py --Ny 8 --Q 45 --V 1.05

Resultados: resultados/p02_resultados.json (se actualiza caso por caso; las claves son "Q=<ml/min>|Ny=<n>").
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tutoriales"))
from P02_inicio import correr_segmento  # noqa: E402

ARCHIVO = RAIZ / "resultados" / "p02_resultados.json"

# Caso base de la guía: SOC 0,5 a la entrada del canal
C_IN_BASE = np.array([500.0, 500.0, 4963.0, 4963.0 * 3 / 5])  # [c_V4, c_V5, c_H, c_HSO4] mol/m3
V_BASE = 1.05      # [V]
H_CANAL = 0.05     # [m] altura del fieltro (CathodeParams.height), solo para graficar y


def correr_celda(Ny, Q_ml_min=45.0, V=V_BASE, c_in=C_IN_BASE, t_final=200.0, verbose=True):
    """Lazo pseudo-2D: Ny segmentos en serie a voltaje V. Devuelve un dict serializable."""
    c = np.asarray(c_in, dtype=float).copy()
    segmentos = []
    I_total = 0.0
    t0 = time.time()
    for j in range(Ny):
        r = correr_segmento(c, V, Ny, Q_ml_min=Q_ml_min, t_final=t_final)
        b = r["balance"]
        err = abs(b["total"] - b["faraday"]) / abs(b["faraday"])
        I_total += r["i"] * r["A_seg"]
        segmentos.append({
            "j": j,
            "y_centro_mm": (j + 0.5) * H_CANAL / Ny * 1e3,
            "i": r["i"],                                   # [A/m2]
            "A_seg": r["A_seg"],                           # [m2]
            "c_entrada": c.tolist(),                       # [mol/m3]
            "c_fieltro": r["c_fieltro"].tolist(),
            "c_mezcla": r["c_mezcla"].tolist(),
            "balance": {k: float(v) for k, v in b.items()},  # [mol/s] de V(V)
            "error_faraday": err,
            "fraccion_sin_penetrar": r["fraccion_sin_penetrar"],
        })
        if verbose:
            print(f"  Q={Q_ml_min:5.1f} Ny={Ny} seg {j + 1}/{Ny}: i = {r['i']:9.2f} A/m2, "
                  f"c_V5 sale = {r['c_mezcla'][1]:7.2f} mol/m3, error Faraday = {err * 100:.3f} %",
                  flush=True)
        c = r["c_mezcla"]          # la salida del segmento j entra al j+1

    Q = r["Q"]                                                  # [m3/s] caudal total de catolito
    consumo_total = Q * (c_in[1] - c[1])                       # [mol/s] V(V) que desaparece
    faraday_total = sum(s["balance"]["faraday"] for s in segmentos)
    return {
        "Ny": Ny, "Q_ml_min": Q_ml_min, "V": V, "c_in": list(map(float, c_in)), "t_final": t_final,
        "I_total": I_total,                                     # [A] (<0 descarga)
        "i_media": I_total / (Ny * segmentos[0]["A_seg"]),      # [A/m2]
        "c_salida": c.tolist(),
        "conversion_V5": (c_in[1] - c[1]) / c_in[1],
        "fraccion_sin_penetrar": segmentos[0]["fraccion_sin_penetrar"],
        "error_faraday_total": abs(consumo_total - faraday_total) / abs(faraday_total),
        "error_faraday_max_segmento": max(s["error_faraday"] for s in segmentos),
        "tiempo_s": time.time() - t0,
        "segmentos": segmentos,
    }


def guardar(res):
    datos = json.loads(ARCHIVO.read_text(encoding="utf8")) if ARCHIVO.exists() else {}
    datos[f"Q={res['Q_ml_min']:g}|Ny={res['Ny']}"] = res
    ARCHIVO.parent.mkdir(exist_ok=True)
    ARCHIVO.write_text(json.dumps(datos, indent=1, ensure_ascii=False), encoding="utf8")


def tabla(resultados):
    """Tabla 1 de la guía, con la desviación respecto de Ny = 1 al mismo caudal."""
    print("\n Q [ml/min]  Ny   I_total [A]   i_media [A/m2]  desv. vs Ny=1 [%]  "
          "X_V5 [%]  err Faraday max seg / total [%]   phi")
    base = {r["Q_ml_min"]: r["I_total"] for r in resultados if r["Ny"] == 1}
    for r in sorted(resultados, key=lambda r: (r["Q_ml_min"], r["Ny"])):
        I1 = base.get(r["Q_ml_min"])
        desv = f"{(r['I_total'] - I1) / I1 * 100:8.3f}" if I1 else "     n/d"
        print(f" {r['Q_ml_min']:9.1f}  {r['Ny']:2d}  {r['I_total']:11.5f}   {r['i_media']:13.2f}  "
              f"{desv:>17}  {r['conversion_V5'] * 100:8.3f}  "
              f"{r['error_faraday_max_segmento'] * 100:12.4f} / {r['error_faraday_total'] * 100:.4f}"
              f"   {r['fraccion_sin_penetrar']:.3f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--Ny", type=int, nargs="+", default=[1, 2, 4, 8])
    ap.add_argument("--Q", type=float, nargs="+", default=[22.5, 45.0, 90.0], help="caudal [ml/min]")
    ap.add_argument("--V", type=float, default=V_BASE, help="voltaje de celda [V]")
    ap.add_argument("--t_final", type=float, default=200.0, help="tiempo por segmento [s]")
    args = ap.parse_args()

    resultados = []
    for Q in args.Q:
        for Ny in args.Ny:
            res = correr_celda(Ny, Q, args.V, t_final=args.t_final)
            guardar(res)
            resultados.append(res)
            print(f"Q = {Q:g} ml/min, Ny = {Ny}: I_total = {res['I_total']:.5f} A "
                  f"({res['tiempo_s']:.0f} s)", flush=True)
    tabla(resultados)
    print(f"\nResultados en {ARCHIVO}")
