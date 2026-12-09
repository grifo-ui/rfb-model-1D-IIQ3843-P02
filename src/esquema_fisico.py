"""
P02 — Esquema físico del modelo pseudo-2D (celda H2–V dividida en segmentos en serie)
=====================================================================================
Dibuja el esquema en dos paneles (no a escala):

  (a) la celda completa a lo largo del canal (eje y): Ny segmentos en serie para el catolito,
      en paralelo eléctricamente (mismo V), con el reparto del caudal entre canal y fieltro;
  (b) un segmento j a través del espesor (eje x): capas del modelo 1D, flujos de especies,
      protones, electrones, H2 y agua, y la mezcla a la salida del segmento.

Abajo resume los flujos de masa, momentum y energía. La nomenclatura es la de src/pseudo2d.py y
tutoriales/P02_inicio.py.

Uso (desde la raíz del repositorio):

    python src/esquema_fisico.py

Salidas: img/esquema_fisico.png y img/esquema_fisico.pdf
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import to_rgb  # noqa: E402
from matplotlib.patches import FancyArrowPatch, Rectangle  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "img" / "esquema_fisico"

# Colores
NAVY, TINTA, TINTA_2 = "#14213D", "#1B1B1B", "#55534E"
V5, V4 = "#E9B10C", "#2E6FBF"                 # VO2+ (V(V), amarillo) y VO2+ (V(IV), azul)
CANAL, MEMB, ACL, AGDL, CANAL_H2 = "#DDE6F0", "#B9B6AE", "#E4EAD8", "#EEF2E6", "#F6F6F3"
C_CATOLITO, C_PROTON, C_ELEC, C_H2, C_AGUA = TINTA, NAVY, "#C2410C", "#2F7D3B", "#3C8DC4"

plt.rcParams.update({"font.family": "Calibri", "font.size": 12, "mathtext.fontset": "custom",
                     "mathtext.rm": "Calibri", "mathtext.it": "Calibri:italic",
                     "mathtext.bf": "Calibri:bold", "savefig.dpi": 220, "savefig.bbox": "tight",
                     "savefig.pad_inches": 0.08})

FONDO_BLANCO = dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9)


# ----------------------------------------------------------------------------------------
# Ayudas de dibujo
def caja(ax, x0, y0, w, h, color, **kw):
    ax.add_patch(Rectangle((x0, y0), w, h, facecolor=color, edgecolor=kw.pop("ec", "none"), **kw))


def flecha(ax, p0, p1, color=TINTA, lw=1.8, ms=14, estilo="-|>", **kw):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle=estilo, mutation_scale=ms, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, **kw))


def mezcla(c1, c2, t):
    a, b = to_rgb(c1), to_rgb(c2)
    return tuple(a[k] + (b[k] - a[k]) * t for k in range(3))


def texto(ax, x, y, s, **kw):
    kw.setdefault("ha", "center")
    kw.setdefault("va", "center")
    kw.setdefault("color", TINTA)
    ax.text(x, y, s, **kw)


# ----------------------------------------------------------------------------------------
def panel_a(ax):
    """Celda completa a lo largo del canal (eje y)."""
    H, n = 5.0, 4                                # altura dibujada y segmentos dibujados
    hs = H / n
    xc, xf, xm, xa, xh, xcol = 0.0, 1.0, 3.2, 3.5, 4.3, 5.0    # bordes izquierdos de cada capa
    xfc = (xf + xm) / 2

    texto(ax, 2.5, H + 3.55, "(a) Celda completa a lo largo del canal (eje y)", fontsize=14.5,
          weight="bold")

    # Capas
    caja(ax, -0.3, 0, 0.3, H, NAVY)                                  # colector (+)
    caja(ax, xc, 0, xf - xc, H, CANAL)
    caja(ax, xm, 0, xa - xm, H, MEMB)
    caja(ax, xa, 0, xh - xa, H, ACL)
    caja(ax, xh, 0, xcol - xh, H, CANAL_H2)
    caja(ax, xcol, 0, 0.3, H, NAVY)                                  # colector (−)

    # Fieltro dividido en segmentos: amarillo (rico en V(V)) en la entrada, azul en la salida
    etiquetas = [r"$j = 1$", r"$j$", r"$j + 1$", r"$j = N_y$"]
    corrientes = [r"$i_1$", r"$i_j$", r"$i_{j+1}$", r"$i_{N_y}$"]
    for k in range(n):
        col = mezcla(V5, V4, 0.12 + 0.62 * k / (n - 1))
        caja(ax, xf, k * hs, xm - xf, hs, col, ec="white", lw=2.5)
        texto(ax, xf + 0.15, k * hs + 0.64 * hs, etiquetas[k], fontsize=14, weight="bold", ha="left",
              color="white" if k >= 2 else TINTA)
        # corriente local: H+ del ánodo al fieltro (descarga); más gruesa a la entrada
        lw = 3.6 - 0.7 * k
        y = k * hs + 0.25 * hs
        flecha(ax, (xh - 0.05, y), (xm - 0.45, y), color=C_PROTON, lw=lw, ms=9 + 3 * lw)
        texto(ax, xh + 0.08, y, corrientes[k], ha="left", fontsize=14, color=C_PROTON, weight="bold")

    # Segmento j destacado (se amplía en el panel b) y su altura
    caja(ax, -0.35, hs, xcol + 0.7, hs, "none", ec=TINTA, lw=1.3, ls="--")
    texto(ax, xm - 0.1, hs + 0.64 * hs, r"altura $H/N_y$", fontsize=11.5, ha="right")

    # Unión entre segmentos: la salida del j entra al j + 1
    texto(ax, xfc, 2 * hs, r"$c_{\mathrm{mezcla},j} = c_{\mathrm{in},j+1}$", fontsize=11.5, bbox=FONDO_BLANCO)

    # Entrada del catolito: se reparte entre canal (Q_ch) y fieltro (Q_ca)
    xs = 1.1
    flecha(ax, (xs, -1.9), (xs, -1.05), lw=2.4, ms=18)
    texto(ax, xs + 0.15, -1.6, r"Catolito desde el tanque: $Q$, $c_{\mathrm{in},1}$ (SOC 0,5)", ha="left",
          fontsize=12)
    ax.plot([0.5, xs, xfc], [-0.6, -1.05, -0.6], color=TINTA, lw=2.0)
    flecha(ax, (0.5, -0.6), (0.5, -0.04), lw=2.0, ms=14)
    flecha(ax, (xfc, -0.6), (xfc, -0.04), lw=2.0, ms=14)
    texto(ax, 0.4, -0.33, r"$Q_{\mathrm{ch}} = \varphi Q$", ha="right", fontsize=12)
    texto(ax, xfc + 0.12, -0.33, r"$Q_{\mathrm{ca}} = (1 - \varphi) Q$", ha="left", fontsize=12)
    # Flujo a lo largo del canal
    flecha(ax, (0.62, 0.25), (0.62, H - 0.25), color="#6E8BAA", lw=2.0)
    texto(ax, 0.28, H / 2 + 0.2, r"Canal: $Q_{\mathrm{ch}}$", rotation=90, fontsize=12.5)

    # Salida mezclada
    flecha(ax, (0.5, H + 0.04), (0.5, H + 1.25), lw=2.2, ms=16)
    flecha(ax, (xf + 0.05, H + 0.04), (0.62, H + 0.75), lw=1.6, ms=12, connectionstyle="arc3,rad=0.25")
    texto(ax, 0.68, H + 1.2, r"Salida: $c_{\mathrm{mezcla},N_y}$", ha="left", fontsize=12)

    # H2 por el canal del ánodo
    xh2 = (xh + xcol) / 2 + 0.12
    flecha(ax, (xh2, -0.85), (xh2, -0.04), color=C_H2, lw=2.0, ms=14)
    texto(ax, xh2, -1.05, r"H$_2$", color=C_H2, fontsize=13, weight="bold")
    flecha(ax, (xh2, H + 0.04), (xh2, H + 0.6), color=C_H2, lw=1.6, ms=12)

    # Rótulos de capas
    texto(ax, xfc + 0.02, H + 0.22, "Fieltro (cátodo)", fontsize=11.5, va="bottom")
    for x, s in [((xm + xa) / 2, "Membrana"), ((xa + xh) / 2, "Ánodo")]:
        texto(ax, x, H + 0.12, s, rotation=90, va="bottom", fontsize=11.5, color=TINTA_2)

    # Circuito externo: mismo V para todos los segmentos
    yw = H + 2.05
    ax.plot([-0.15, -0.15, 1.95], [H, yw, yw], color=TINTA_2, lw=1.4)
    ax.plot([3.05, xcol + 0.15, xcol + 0.15], [yw, yw, H], color=TINTA_2, lw=1.4)
    caja(ax, 1.95, yw - 0.22, 1.1, 0.44, "white", ec=TINTA_2, lw=1.4)
    texto(ax, 2.5, yw, "carga", fontsize=12)
    flecha(ax, (4.6, yw), (3.6, yw), color=C_ELEC, lw=2.0, ms=13)
    texto(ax, 4.1, yw + 0.12, r"e$^-$", color=C_ELEC, fontsize=12.5, va="bottom", weight="bold")
    texto(ax, -0.15, H + 0.12, "+", fontsize=17, weight="bold", color=NAVY, va="bottom", ha="right")
    texto(ax, xcol + 0.2, H + 0.12, "−", fontsize=17, weight="bold", color=NAVY, va="bottom", ha="left")
    texto(ax, 2.5, yw + 0.55, r"$V$ igual en todos los segmentos;   $I_{\mathrm{total}} = \Sigma_j\, i_j A_{\mathrm{seg}}$",
          fontsize=12, va="bottom")

    # Eje y
    flecha(ax, (6.05, 0.3), (6.05, H - 0.3), color=TINTA_2, lw=1.5, ms=13)
    texto(ax, 6.25, H / 2, r"$y$", fontsize=16, color=TINTA_2)
    return H, hs


def panel_b(ax, H):
    """Segmento j a través del espesor (eje x)."""
    x0 = 9.6
    capas = [("Canal", 1.4, CANAL), ("Fieltro de carbono\n(cátodo poroso)", 3.6, None),
             ("Mem-\nbrana", 0.6, MEMB), ("ACL", 1.0, ACL), ("AGDL", 1.2, AGDL), ("Canal\nH$_2$", 1.2, CANAL_H2)]
    bordes = [x0]
    for _, w, _ in capas:
        bordes.append(bordes[-1] + w)
    xc0, xf0, xm0, xa0, xg0, xh0, xh1 = bordes
    xmid = (x0 + xh1) / 2
    xcc, xfc = (xc0 + xf0) / 2, (xf0 + xm0) / 2

    texto(ax, xmid, H + 3.55, r"(b) Segmento $j$ a través del espesor (eje $x$)", fontsize=14.5, weight="bold")

    # Capas (el fieltro con el color del segmento j) y colectores
    caja(ax, x0 - 0.25, 0, 0.25, H, NAVY)
    caja(ax, xh1, 0, 0.25, H, NAVY)
    for (nombre, w, col), xi in zip(capas, bordes):
        caja(ax, xi, 0, w, H, col if col else mezcla(V5, V4, 0.33))
    caja(ax, x0 - 0.3, -0.05, xh1 - x0 + 0.6, H + 0.1, "none", ec=TINTA, lw=1.3, ls="--")

    # Nombres y variables de cada capa (las incógnitas del modelo 1D)
    variables = [r"$c_{\mathrm{in},j}$ (fija)",
                 r"$c_{\mathrm{V4}}, c_{\mathrm{V5}}, c_{\mathrm{H}}, c_{\mathrm{HSO4}}$" + "\n"
                 + r"$\Phi_{\mathrm{el}}, \Phi_{\mathrm{io}}$",
                 r"$\lambda$" + "\n" + r"$\Phi_{\mathrm{io}}$",
                 r"$c_{\mathrm{H2}}$" + "\nvapor\n" + r"$s$, $\eta$",
                 r"$c_{\mathrm{H2}}$" + "\nvapor\n" + r"$s$",
                 ""]
    for (nombre, w, _), xi, var in zip(capas, bordes, variables):
        texto(ax, xi + w / 2, -0.95, nombre, fontsize=11.5, va="top", weight="bold", linespacing=1.0)
        if var:
            texto(ax, xi + w / 2, -1.75, var, fontsize=10.5, va="top", color=TINTA_2, linespacing=1.15)

    # Eje x
    flecha(ax, (x0, -3.15), (xh1, -3.15), color=TINTA_2, lw=1.5, ms=13)
    texto(ax, xh1 + 0.25, -3.15, r"$x$", fontsize=16, color=TINTA_2)

    # --- Catolito: entra por abajo a canal y fieltro, sube y se mezcla arriba ---
    flecha(ax, (xcc, -0.75), (xcc, -0.04), lw=2.0, ms=14)
    flecha(ax, (xfc, -0.75), (xfc, -0.04), lw=2.0, ms=14)
    texto(ax, xc0 - 0.4, -0.45, r"$c_{\mathrm{in},j}$", ha="right", fontsize=13)
    flecha(ax, (xcc + 0.2, 0.3), (xcc + 0.2, 3.7), color="#6E8BAA", lw=2.0)
    texto(ax, xcc - 0.15, 2.4, r"$Q_{\mathrm{ch}}$", rotation=90, fontsize=12.5)
    for xx in (xf0 + 0.25, xm0 - 0.25):
        flecha(ax, (xx, 0.3), (xx, 3.5), color=TINTA_2, lw=1.4, ms=11)
    texto(ax, xfc + 0.1, 0.45, r"$Q_{\mathrm{ca}}$ (velocidad $u_{\mathrm{ip}}$)", fontsize=11.5)
    # Difusión desde el canal hacia el fieltro en x = 0
    flecha(ax, (xc0 + 0.95, 1.1), (xf0 + 0.9, 1.1), color=C_CATOLITO, lw=1.8, ms=13)
    texto(ax, xf0 + 0.1, 1.33, r"$N_0$ (difusión)", fontsize=11.5, va="bottom", bbox=FONDO_BLANCO)
    # Reacción y mezcla completa en el fieltro
    texto(ax, xfc, 3.0, r"VO$_2^+$ + 2H$^+$ + e$^-$ → VO$^{2+}$ + H$_2$O", fontsize=11.5, bbox=FONDO_BLANCO)
    texto(ax, xfc, 2.45, r"mezcla completa en $y$: $\bar{c}_j$", fontsize=11.5, bbox=FONDO_BLANCO)
    # Salida: mezcla del canal y del fieltro
    nodo = (xf0 + 0.3, H + 1.0)
    flecha(ax, (xcc, H + 0.04), (nodo[0] - 0.08, nodo[1] - 0.05), lw=1.8, ms=12)
    flecha(ax, (xfc, H + 0.04), (nodo[0] + 0.1, nodo[1] - 0.05), lw=1.8, ms=12)
    flecha(ax, nodo, (nodo[0], nodo[1] + 0.75), lw=2.2, ms=15)
    texto(ax, nodo[0] + 0.18, nodo[1] + 0.5, r"$c_{\mathrm{mezcla},j} = \dfrac{Q_{\mathrm{ca}}\,\bar{c}_j"
          r" + Q_{\mathrm{ch}}\,c_{\mathrm{in},j} - A_{\mathrm{seg}} N_0}{Q}$  → segmento $j + 1$",
          ha="left", fontsize=12)

    # --- Protones (corriente), electrones, H2 y agua ---
    flecha(ax, (xa0 + 0.6, 3.98), (xm0 - 0.6, 3.98), color=C_PROTON, lw=2.6, ms=16)
    texto(ax, xa0 + 0.7, 3.98, r"H$^+$ ($i_j$)", fontsize=12.5, color=C_PROTON, ha="left", weight="bold")
    texto(ax, (xa0 + xg0) / 2, 2.85, r"H$_2$ → 2H$^+$ + 2e$^-$", rotation=90, fontsize=9.5)
    flecha(ax, (xm0 - 0.35, 1.85), (xh0 + 0.3, 1.85), color=C_AGUA, lw=1.8, ms=13, estilo="<|-|>")
    texto(ax, xg0 + 0.25, 1.7, "H$_2$O (difusión, arrastre\nelectro-osmótico, cambio de fase)",
          fontsize=10.5, color=C_AGUA, va="top", linespacing=1.05)
    flecha(ax, (xh1 - 0.3, 0.6), (xa0 + 0.15, 0.6), color=C_H2, lw=2.0, ms=14)
    texto(ax, (xg0 + xh0) / 2, 0.68, r"H$_2$", fontsize=12, color=C_H2, va="bottom", weight="bold")
    flecha(ax, (xh1 - 0.3, 0.2), (xh1 - 0.3, 3.6), color=C_H2, lw=1.6, ms=12)
    # Electrones por la fase sólida: salen de la ACL hacia el colector (−), recorren el circuito externo
    # (panel a) y entran al fieltro desde el colector (+)
    flecha(ax, (x0 - 0.12, 4.55), (xf0 + 0.9, 4.55), color=C_ELEC, lw=2.0, ms=13)
    texto(ax, xc0 + 0.1, 4.62, r"e$^-$ desde el circuito externo", color=C_ELEC, fontsize=11.5, va="bottom",
          ha="left", weight="bold", bbox=FONDO_BLANCO)
    flecha(ax, (xa0 + 0.2, 4.55), (xh1 + 0.12, 4.55), color=C_ELEC, lw=2.0, ms=13)
    texto(ax, xh1 - 0.1, 4.62, r"e$^-$ hacia el circuito externo", color=C_ELEC, fontsize=11.5, va="bottom",
          ha="right", weight="bold", bbox=FONDO_BLANCO)
    texto(ax, x0 - 0.12, H + 0.12, "+", fontsize=17, weight="bold", color=NAVY, va="bottom")
    texto(ax, xh1 + 0.12, H + 0.12, "−", fontsize=17, weight="bold", color=NAVY, va="bottom")
    return x0, xh1


def resumen(ax, x_izq, x_der):
    """Flujos de masa, momentum y energía, y leyenda de colores."""
    y = -3.95
    filas = [
        ("Masa:", r"catolito en serie entre segmentos ($c_{\mathrm{in},j+1} = c_{\mathrm{mezcla},j}$); en cada uno, "
                  r"convección en el fieltro ($Q_{\mathrm{ca}}$), difusión desde el canal ($N_0$) y reacción; "
                  r"H$^+$ y agua cruzan la membrana y el H$_2$ llega por su canal."),
        ("Momentum:", r"canal y fieltro en paralelo con la misma caída de presión, "
                      r"$\Delta P_{\mathrm{canal}}(Q_{\mathrm{ch}}) = \Delta P_{\mathrm{fieltro}}(Q_{\mathrm{ca}})$ "
                      r"(Darcy con Kozeny–Carman en el fieltro; laminar más codos en el canal); define "
                      r"$\varphi = Q_{\mathrm{ch}}/Q$."),
        ("Energía:", r"celda isotérmica ($T$ = 32 °C, sin balance de energía); energía eléctrica entregada "
                     r"$P = V\,I_{\mathrm{total}}$."),
    ]
    for k, (titulo, cuerpo) in enumerate(filas):
        yy = y - 0.5 * k
        texto(ax, x_izq, yy, titulo, ha="left", fontsize=12, weight="bold")
        texto(ax, x_izq + 2.0, yy, cuerpo, ha="left", fontsize=12)
    # Leyenda de colores de las flechas
    yl = y - 1.75
    items = [(C_CATOLITO, "catolito (V, H$^+$, HSO$_4^-$)"), (C_PROTON, "H$^+$ / corriente $i_j$"),
             (C_ELEC, "electrones"), (C_H2, "H$_2$"), (C_AGUA, "agua")]
    xx = x_izq
    for col, s in items:
        flecha(ax, (xx, yl), (xx + 0.7, yl), color=col, lw=2.2, ms=13)
        texto(ax, xx + 0.85, yl, s, ha="left", fontsize=11.5)
        xx += 0.85 + 0.135 * len(s.replace("$", "").replace("^", "").replace("_", "")) + 0.6
    texto(ax, x_der, yl, "No a escala.", ha="right", fontsize=11, color=TINTA_2)


# ----------------------------------------------------------------------------------------
if __name__ == "__main__":
    fig, ax = plt.subplots(figsize=(16, 9.8))
    ax.set_aspect("equal")
    ax.axis("off")
    H, hs = panel_a(ax)
    x0, xh1 = panel_b(ax, H)
    # Líneas de ampliación del segmento j (panel a) al panel b
    for ya, yb in [(hs, -0.05), (2 * hs, H + 0.05)]:
        ax.plot([5.35, x0 - 0.3], [ya, yb], color=TINTA_2, lw=1.0, ls=":")
    resumen(ax, -0.35, xh1 + 0.3)
    ax.set_xlim(-0.6, xh1 + 0.6)
    ax.set_ylim(-6.1, H + 3.9)
    SALIDA.parent.mkdir(exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(SALIDA.with_suffix("." + ext), facecolor="white")
    print("Guardado", SALIDA.with_suffix(".png"))
