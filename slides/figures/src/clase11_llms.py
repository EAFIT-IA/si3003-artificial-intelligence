"""Figuras de la Clase 11 (LLMs).

Uso (desde la raíz del repo):
    python slides/figures/src/clase11_llms.py
Genera SVG en slides/figures/clase11/. Las probabilidades salen de los logits
ilustrativos de LOGITS: no son salidas de un modelo real.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parents[1] / "clase11"
BLACK, GRAY, LIGHT = "#111111", "#777777", "#d0d0d0"
BLUE, ORANGE = "#3182bd", "#e6550d"
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "path", "font.size": 14})

LOGITS = {"sofá": 3.0, "tapete": 2.4, "techo": 1.6, "jardín": 1.0, "carro": 0.2, "lunes": -1.5}


def softmax(z, T=1.0):
    z = np.asarray(z, dtype=float) / T
    e = np.exp(z - z.max())
    return e / e.sum()


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", transparent=True)
    plt.close(fig)


def box(ax, x, y, w, h, text, fc="white", ec=BLACK, color=BLACK, size=14, weight="normal"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=fc, ec=ec, lw=1.6))
    ax.text(x, y, text, ha="center", va="center", fontsize=size, color=color, weight=weight)


def arrow(ax, a, b, color=BLACK, style="-|>", rad=0.0, lw=1.8):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle=style, color=color, lw=lw,
                                                    connectionstyle=f"arc3,rad={rad}"))


def bars(ax, words, p, colors, xmax=None, size=14):
    y = np.arange(len(words))[::-1]
    ax.barh(y, p, color=colors, height=0.66)
    ax.set_yticks(y, words, fontsize=size)
    m = xmax or max(p) * 1.25
    for yi, pi in zip(y, p):
        ax.text(pi + m * 0.02, yi, f"{pi:.2f}", va="center", fontsize=size - 1)
    ax.set_xlim(0, m)
    ax.set_xticks([])
    for s in ("top", "right", "bottom"):
        ax.spines[s].set_visible(False)
    ax.tick_params(left=False)


def prediccion():
    fig, ax = plt.subplots(figsize=(6.4, 4))
    p = softmax(list(LOGITS.values()))
    bars(ax, list(LOGITS), p, [BLUE] + [LIGHT] * 5)
    ax.set_title("P( siguiente | «El gato duerme en el» )", fontsize=15, loc="left")
    save(fig, "prediccion.svg")


def tuberia():
    fig, ax = plt.subplots(figsize=(14, 4.1))
    xs = [1.0, 3.35, 5.7, 8.05, 10.4, 12.75]
    top = ["Texto", "Tokens", "Embeddings", "Transformer\n× N", "Logits", "Probabilidades"]
    sub = ["«El gato duerme»", "[412, 9031, 5520]", "un vector\npor token", "mezcla el contexto\n(atención)",
           "un número por\ntoken del vocabulario", "softmax"]
    for i, (x, t, s) in enumerate(zip(xs, top, sub)):
        box(ax, x, 2.2, 1.95, 0.85, t, fc=BLACK if i == 3 else "white", color="white" if i == 3 else BLACK, size=12.5,
            weight="bold")
        ax.text(x, 1.55, s, ha="center", va="top", fontsize=12.5, color=GRAY)
        if i:
            arrow(ax, (xs[i - 1] + 1.0, 2.2), (x - 1.0, 2.2))
    ax.plot([12.75, 12.75, 1.0], [2.68, 3.45, 3.45], color=ORANGE, lw=2)
    arrow(ax, (1.0, 3.47), (1.0, 2.66), color=ORANGE, lw=2)
    ax.text(6.9, 3.56, "elegir un token, agregarlo al texto y repetir", ha="center", color=ORANGE, fontsize=15)
    ax.set_xlim(-0.1, 13.9)
    ax.set_ylim(0.75, 3.95)
    ax.axis("off")
    save(fig, "tuberia.svg")


def embeddings():
    pts = {"perro": (1.0, 3.1), "gato": (1.5, 3.5), "caballo": (0.7, 2.5), "lunes": (4.2, 3.3), "martes": (4.7, 3.0),
           "viernes": (4.4, 2.5), "Python": (3.5, 0.7), "Java": (4.1, 0.95), "código": (3.0, 1.1)}
    fig, ax = plt.subplots(figsize=(6.6, 4.8))
    for i, (w, (x, y)) in enumerate(pts.items()):
        c = [BLUE, ORANGE, BLACK][i // 3]
        ax.scatter(x, y, s=70, color=c)
        ax.text(x + 0.12, y + 0.06, w, fontsize=15, color=c)
    ax.set_xlim(0.2, 5.7)
    ax.set_ylim(0.2, 4.1)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "embeddings.svg")


def mascara():
    toks = ["El", "gato", "duerme", "en", "el"]
    rng = np.random.default_rng(4)
    z = rng.normal(size=(5, 5)) * 1.1
    z[np.triu_indices(5, 1)] = -np.inf
    a = np.exp(z)
    a /= a.sum(1, keepdims=True)
    fig, ax = plt.subplots(figsize=(5.4, 5))
    ax.imshow(np.where(a > 0, a, np.nan), cmap="Blues", vmin=0, vmax=1.1)
    for i in range(5):
        for j in range(5):
            if j <= i:
                ax.text(j, i, f"{a[i, j]:.2f}", ha="center", va="center", fontsize=13,
                        color="white" if a[i, j] > 0.62 else BLACK)
            else:
                ax.text(j, i, "✕", ha="center", va="center", fontsize=14, color="#bbbbbb")
    ax.set_xticks(range(5), toks, fontsize=14)
    ax.set_yticks(range(5), toks, fontsize=14)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.set_ylabel("cada token (fila)…", fontsize=13, color=GRAY)
    ax.set_xlabel("…mira solo hacia atrás (columnas)", fontsize=13, color=GRAY)
    for s in ax.spines.values():
        s.set_visible(False)
    save(fig, "mascara.svg")


def bloque():
    fig, ax = plt.subplots(figsize=(4.8, 5.6))
    ax.add_patch(FancyBboxPatch((0.35, 1.0), 4.0, 3.3, boxstyle="round,pad=0.02,rounding_size=0.15", fc="#f4f4f4",
                                ec=GRAY, lw=1.4, ls="--"))
    ax.text(4.55, 2.65, "× N", fontsize=19, weight="bold", va="center")
    box(ax, 2.35, 1.85, 3.3, 0.75, "Atención multi-cabeza\ncon máscara causal", size=13)
    box(ax, 2.35, 3.45, 3.3, 0.75, "Red feed-forward", size=13)
    box(ax, 2.35, 0.25, 3.3, 0.6, "Embeddings + posición", size=13)
    box(ax, 2.35, 5.0, 3.3, 0.6, "Capa lineal + softmax", size=13)
    for a, b in ((0.57, 1.44), (2.26, 3.04), (3.86, 4.67)):
        arrow(ax, (2.35, a), (2.35, b))
    ax.set_xlim(0.2, 5.3)
    ax.set_ylim(-0.15, 5.45)
    ax.axis("off")
    save(fig, "bloque.svg")


def temperatura():
    z = list(LOGITS.values())
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 3.9))
    for ax, T, t in zip(axs, (0.3, 1.0, 2.0), ("casi siempre el mismo", "la distribución del modelo", "más plana, más variada")):
        p = softmax(z, T)
        bars(ax, list(LOGITS), p, [BLUE] * 6, xmax=1.15)
        ax.set_title(f"T = {T:g}", fontsize=18, weight="bold", loc="left")
        ax.set_xlabel(t, fontsize=13, color=GRAY)
    fig.subplots_adjust(wspace=0.42)
    save(fig, "temperatura.svg")


def topk_topp():
    p = softmax(list(LOGITS.values()))
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.0))
    k = 2
    n = int(np.searchsorted(np.cumsum(p), 0.9) + 1)
    for ax, keep, t in zip(axs, (k, n), (f"top-k, k = {k}", "top-p, p = 0.9")):
        bars(ax, list(LOGITS), p, [ORANGE if i < keep else LIGHT for i in range(6)], xmax=0.62)
        ax.axhline(5 - keep + 0.5, color=BLACK, ls="--", lw=1.4)
        ax.text(0.61, 5 - keep + 0.58, f"suma = {p[:keep].sum():.2f}", ha="right", va="bottom", fontsize=13)
        ax.set_title(t, fontsize=17, weight="bold", loc="left")
    fig.subplots_adjust(wspace=0.35)
    save(fig, "topk-topp.svg")


def entrenamiento():
    fig, ax = plt.subplots(figsize=(14, 4.3))
    cols = [("1 · Preentrenamiento", "Predecir el siguiente token", "Billones de tokens\nde la web, libros, código", "Modelo base:\ncompleta texto"),
            ("2 · Ajuste con instrucciones", "Imitar buenas respuestas", "Miles de ejemplos\n(pregunta, respuesta)", "Asistente:\nsigue instrucciones"),
            ("3 · Refuerzo con preferencias", "Maximizar una recompensa", "Comparaciones:\n¿A o B es mejor?", "Asistente alineado:\nrespuestas preferidas")]
    for i, (t, obj, data, out) in enumerate(cols):
        x = 2.2 + 4.7 * i
        box(ax, x, 3.35, 4.1, 0.75, t, fc=BLACK, color="white", weight="bold", size=12.5)
        ax.text(x, 2.65, obj, ha="center", va="center", fontsize=14.5)
        ax.text(x, 1.85, data, ha="center", va="center", fontsize=13, color=GRAY)
        box(ax, x, 0.7, 3.5, 0.85, out, size=13.5, ec=BLUE)
        if i:
            arrow(ax, (x - 2.62, 3.35), (x - 2.08, 3.35))
    ax.set_xlim(0, 13.9)
    ax.set_ylim(0.1, 3.9)
    ax.axis("off")
    save(fig, "entrenamiento.svg")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for f in (prediccion, tuberia, embeddings, mascara, bloque, temperatura, topk_topp, entrenamiento):
        f()
    print({k: round(float(v), 3) for k, v in zip(LOGITS, softmax(list(LOGITS.values())))})
