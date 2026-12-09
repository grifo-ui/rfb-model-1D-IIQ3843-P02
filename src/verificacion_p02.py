"""
P02 — Tabla de verificación de la guía (docs/proyectos/P02_pseudo2D.md, sección «Verificación»)
=============================================================================================
Pruebas 1–3: se leen de resultados/p02_resultados.json (barrido ya corrido con src/pseudo2d.py).
Pruebas 4–5: se corren aquí (~3 min): estado cuasi-estacionario y caudal muy alto.

    python src/verificacion_p02.py

Salida: tabla en pantalla y en resultados/p02_verificacion.md
"""
import json
import sys
import warnings
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tutoriales"))
sys.path.insert(0, str(RAIZ / "src"))
warnings.filterwarnings("ignore", category=RuntimeWarning)
from P02_inicio import correr_segmento  # noqa: E402
from pseudo2d import correr_celda, C_IN_BASE, V_BASE  # noqa: E402

ARCHIVO = RAIZ / "resultados" / "p02_resultados.json"
SALIDA = RAIZ / "resultados" / "p02_verificacion.md"


def coma(v, f):
    return format(v, f).replace(".", ",")


def main():
    casos = {(r["Q_ml_min"], r["Ny"]): r for r in json.loads(ARCHIVO.read_text(encoding="utf8")).values()}
    filas = []

    # 1. Ny = 1 reproduce el caso de referencia de la guía
    i1 = casos[(45.0, 1)]["segmentos"][0]["i"]
    filas.append(("Ny = 1 (45 ml/min)", "i = −1141,8 A/m² (±0,5)", f"i = {coma(i1, '.2f')} A/m²",
                  abs(i1 + 1141.8) <= 0.5))

    # 2. Faraday por segmento y total, en todos los casos
    e_seg = max(r["error_faraday_max_segmento"] for r in casos.values()) * 100
    e_tot = max(r["error_faraday_total"] for r in casos.values()) * 100
    filas.append((f"Faraday por segmento y total ({len(casos)} casos)", "< 1 %",
                  f"máx. {coma(e_seg, '.3f')} % / {coma(e_tot, '.3f')} %", e_seg < 1 and e_tot < 1))

    # 3. Convergencia: el cambio de I_total al duplicar Ny disminuye
    textos, ok = [], True
    nys = sorted({n for _, n in casos})
    for Q in sorted({q for q, _ in casos}):
        I = [casos[(Q, n)]["I_total"] for n in nys]
        pasos = [abs((I[k + 1] - I[k]) / I[k]) * 100 for k in range(len(I) - 1)]
        ok &= all(a > b for a, b in zip(pasos, pasos[1:]))
        textos.append(f"{coma(Q, 'g')}: " + " → ".join(coma(p, '.2f') for p in pasos) + " %")
    filas.append(("Convergencia en Ny (" + "→".join(map(str, nys)) + ")", "cambio relativo decreciente", "; ".join(textos), ok))

    # 4. Estado cuasi-estacionario (corre 2 segmentos)
    print("Prueba 4: cuasi-estacionario (primer segmento, Ny = 8, 45 ml/min)...", flush=True)
    a = correr_segmento(C_IN_BASE, V_BASE, 8, 45.0, t_final=150.0)["c_mezcla"][1]
    b = correr_segmento(C_IN_BASE, V_BASE, 8, 45.0, t_final=200.0)["c_mezcla"][1]
    filas.append(("Cuasi-estacionario", "Δc_V5 de salida entre 150 s y 200 s < 0,1 mol/m³",
                  f"{coma(abs(a - b), '.4f')} mol/m³", abs(a - b) < 0.1))

    # 5. Caudal muy alto (corre 1 + 4 segmentos)
    print("Prueba 5: caudal alto (500 ml/min, Ny = 1 y 4)...", flush=True)
    r1 = correr_celda(1, 500.0, verbose=False)
    r4 = correr_celda(4, 500.0, verbose=False)
    ii = [s["i"] for s in r4["segmentos"]]
    disp = (max(ii) - min(ii)) / abs(sum(ii) / len(ii)) * 100
    desv500 = (r4["I_total"] - r1["I_total"]) / r1["I_total"] * 100
    desv45 = (casos[(45.0, 4)]["I_total"] - casos[(45.0, 1)]["I_total"]) / casos[(45.0, 1)]["I_total"] * 100
    filas.append(("Caudal muy alto (500 ml/min, Ny = 4)", "i(y) casi uniforme (dispersión < 2 %)",
                  f"dispersión {coma(disp, '.2f')} %; desviación vs. Ny = 1: {coma(desv500, '.2f')} % "
                  f"(a 45 ml/min: {coma(desv45, '.2f')} %)", disp < 2 and desv500 < desv45))

    md = ["| Prueba | Criterio | Resultado | ¿Pasa? |", "|---|---|---|---|"]
    md += [f"| {p} | {c} | {r} | {'✔' if ok else '✘'} |" for p, c, r, ok in filas]
    texto = "\n".join(md)
    SALIDA.write_text(texto + "\n", encoding="utf8")
    print("\n" + texto + f"\n\nGuardado en {SALIDA}")
    return all(ok for *_, ok in filas)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
