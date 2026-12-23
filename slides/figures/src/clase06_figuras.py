"""Figuras de la Clase 06 (cómo aprende una red).

Uso (desde la raíz del repo; requiere matplotlib, torch y torchvision):
    python slides/figures/src/clase06_figuras.py            # todas
    python slides/figures/src/clase06_figuras.py diagramas  # sin entrenar nada
Genera SVG en slides/figures/clase06/. Las curvas salen de entrenar de verdad
con MNIST (se descarga en data/); toma alrededor de un minuto en CPU.
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch

OUT = Path(__file__).resolve().parents[1] / "clase06"
DATA = Path(__file__).resolve().parents[3] / "data"
INK, GRAY, LIGHT, BLUE, ORANGE = "#111111", "#666666", "#d9d9d9", "#3182bd", "#e6550d"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "svg.fonttype": "none", "font.size": 14,
    "axes.edgecolor": GRAY, "axes.labelcolor": INK, "xtick.color": GRAY, "ytick.color": GRAY,
    "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 2.2,
})


def guardar(fig, nombre):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{nombre}.svg", bbox_inches="tight", transparent=True)
    plt.close(fig)


def lienzo(ancho, alto):
    fig, ax = plt.subplots(figsize=(ancho, alto))
    ax.set(xlim=(0, ancho), ylim=(0, alto), aspect="equal")
    ax.axis("off")
    return fig, ax


def caja(ax, x, y, w, h, texto, color=INK, relleno="white", tinta=INK, size=14):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.1",
                                fc=relleno, ec=color, lw=1.8, zorder=3))
    ax.text(x, y, texto, ha="center", va="center", color=tinta, fontsize=size, zorder=4)


def flecha(ax, a, b, color=INK, lw=1.8):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, shrinkA=0, shrinkB=0), zorder=2)


def reglas_vs_datos():
    fig, ax = lienzo(11, 4.6)
    for y, titulo, entradas, centro, salida, relleno, tinta in [
            (3.45, "Programación clásica", ("Reglas", "Datos"), "Programa", "Respuestas", "white", INK),
            (1.05, "Aprendizaje automático", ("Respuestas", "Datos"), "Entrenamiento", "Reglas (modelo)", BLUE, "white")]:
        ax.text(0, y + 1.0, titulo, fontsize=15, weight="bold", color=INK)
        for dy, e in zip((0.38, -0.38), entradas):
            caja(ax, 1.5, y + dy, 2.6, 0.62, e)
            flecha(ax, (2.8, y + dy), (4.2, y + dy * 0.4))
        caja(ax, 5.6, y, 2.8, 1.1, centro, color=relleno if relleno != "white" else INK, relleno=relleno, tinta=tinta)
        flecha(ax, (7.0, y), (8.1, y))
        caja(ax, 9.5, y, 2.8, 0.8, salida)
    guardar(fig, "reglas-vs-datos")


def recta():
    fig, ejes = plt.subplots(1, 3, figsize=(13, 4), sharey=True)
    xs, ys = np.array([1, 2]), np.array([3, 5])
    for ax, (m, b) in zip(ejes, [(-1, 5), (0, 4), (2, 1)]):
        t = np.array([0, 3])
        ax.plot(t, m * t + b, color=BLUE)
        for x, y in zip(xs, ys):
            p = m * x + b
            if p != y:
                ax.plot([x, x], [y, p], color=ORANGE, ls="--")
                ax.text(x + 0.08, (y + p) / 2, f"{p - y:+d}".replace("-", "−"), color=INK, va="center")
        ax.scatter(xs, ys, color=INK, s=70, zorder=3)
        mse = ((m * xs + b - ys) ** 2).mean()
        ax.set(xlim=(0, 3), ylim=(0, 7.5), xticks=range(4), xlabel="x", title=f"m = {m}, b = {b}\nMSE = {mse:g}".replace("-", "−"))
    ejes[0].set_ylabel("y")
    guardar(fig, "recta-mse")


def tasas():
    """Tres tasas de aprendizaje sobre la pérdida L(w) = (w - 2)², 8 pasos desde w = -1."""
    fig, ejes = plt.subplots(1, 3, figsize=(13, 3.7), sharey=True)
    t = np.linspace(-2.95, 6.95, 200)
    for ax, lr, nombre in zip(ejes, (0.03, 0.3, 1.03), ("muy pequeña", "adecuada", "muy grande")):
        w = [-1.0]
        for _ in range(8):
            w.append(w[-1] - lr * 2 * (w[-1] - 2))
        w = np.array(w)
        ax.plot(t, (t - 2) ** 2, color=GRAY, lw=1.5)
        ax.plot(w, (w - 2) ** 2, color=ORANGE, marker="o", ms=8, mec="white", lw=1.4, clip_on=False)
        ax.set(xlim=(-3.2, 7.2), ylim=(-0.8, 25), xlabel="w", title=f"tasa {nombre}", xticks=[], yticks=[])
    ejes[0].set_ylabel("pérdida")
    guardar(fig, "tasas")


def neurona():
    fig, ax = lienzo(9, 4.4)
    ys = (3.7, 2.2, 0.7)
    for i, y in enumerate(ys, 1):
        ax.add_patch(Circle((0.6, y), 0.42, fc="white", ec=INK, lw=1.8, zorder=3))
        ax.text(0.6, y, f"$x_{i}$", ha="center", va="center", fontsize=17, zorder=4)
        flecha(ax, (1.02, y), (3.35, 2.2 + (y - 2.2) * 0.25))
        ax.text(2.0, 2.2 + (y - 2.2) * 0.72 + 0.24, f"$w_{i}$", ha="center", fontsize=16, color=INK)
    ax.add_patch(Circle((4.2, 2.2), 0.9, fc="white", ec=BLUE, lw=2.4, zorder=3))
    ax.text(4.2, 2.2, "$z=\\sum w_i x_i + b$", ha="center", va="center", fontsize=11.5, zorder=4)
    flecha(ax, (5.1, 2.2), (5.75, 2.2))
    caja(ax, 6.5, 2.2, 1.5, 0.9, "$g(z)$", size=17)
    flecha(ax, (7.25, 2.2), (8.1, 2.2))
    ax.text(8.45, 2.2, "$a$", ha="center", va="center", fontsize=20)
    ax.text(4.2, 0.95, "suma ponderada", ha="center", fontsize=13, color=GRAY)
    ax.text(6.5, 1.4, "activación", ha="center", fontsize=13, color=GRAY)
    guardar(fig, "neurona")


def activaciones():
    fig, ejes = plt.subplots(1, 3, figsize=(12, 3.4))
    z = np.linspace(-5, 5, 300)
    for ax, (n, f, lim) in zip(ejes, [("Lineal: z", z, (-5, 5)), ("ReLU: max(0, z)", np.maximum(0, z), (-0.5, 5)),
                                      ("Sigmoide: 1 / (1 + e⁻ᶻ)", 1 / (1 + np.exp(-z)), (-0.1, 1.1))]):
        ax.axhline(0, color=LIGHT, lw=1)
        ax.axvline(0, color=LIGHT, lw=1)
        ax.plot(z, f, color=BLUE, lw=2.6)
        ax.set(title=n, ylim=lim, xlabel="z")
    fig.tight_layout()
    guardar(fig, "activaciones")


def red_mnist():
    fig, ax = lienzo(12, 5)
    capas = [(1.0, 6, "784", "píxeles\n(28×28)"), (4.3, 6, "512", "capa oculta\nReLU"),
             (7.6, 6, "512", "capa oculta\nReLU"), (10.9, 5, "10", "logits\n(uno por dígito)")]
    pos = [[(x, 2.9 + (i - (n - 1) / 2) * 0.58) for i in range(n)] for x, n, *_ in capas]
    for a, b in zip(pos, pos[1:]):
        for p in a:
            for q in b:
                ax.plot(*zip(p, q), color=LIGHT, lw=0.8, zorder=1)
    for (x, n, num, txt), ps in zip(capas, pos):
        for i, p in enumerate(ps):
            if i == n // 2 and num != "10":
                ax.text(*p, "⋮", ha="center", va="center", fontsize=18, bbox=dict(fc="white", ec="none", pad=1), zorder=4)
            else:
                ax.add_patch(Circle(p, 0.19, fc=BLUE if 0 < capas.index((x, n, num, txt)) < 3 else "white",
                                    ec=INK, lw=1.4, zorder=3))
        ax.text(x, 4.95, num, ha="center", va="center", fontsize=17, weight="bold")
        ax.text(x, 0.35, txt, ha="center", va="center", fontsize=13, color=GRAY)
    for x, t in ((2.65, "401 920"), (5.95, "262 656"), (9.25, "5 130")):
        ax.text(x, 4.95, t, ha="center", va="center", fontsize=13, color=ORANGE)
    guardar(fig, "red-mnist")


def grafo_backprop():
    fig, ax = lienzo(13, 4.4)
    nodos = [(0.7, "x", "2"), (3.6, "z", "2"), (6.2, "a", "2"), (9.0, "ŷ", "1"), (12.0, "L", "4")]
    for (x0, *_), (x1, *_), op in zip(nodos, nodos[1:], ("w₁x + b₁", "ReLU", "w₂a + b₂", "(ŷ − y)²")):
        flecha(ax, (x0 + 0.5, 2.2), (x1 - 0.5, 2.2))
        ax.text((x0 + x1) / 2, 1.72, op, ha="center", fontsize=12.5, color=GRAY)
    for x, n, v in nodos:
        ax.add_patch(Circle((x, 2.2), 0.5, fc="white", ec=INK, lw=2, zorder=3))
        ax.text(x, 2.2, n, ha="center", va="center", fontsize=18, zorder=4)
        ax.text(x, 1.25, v, ha="center", va="center", fontsize=16, color=BLUE, weight="bold")
    for x, t in ((2.15, "w₁ = 0.5\nb₁ = 1"), (7.6, "w₂ = −1\nb₂ = 3"), (10.5, "y = 3")):
        ax.text(x, 3.3, t, ha="center", va="center", fontsize=14)
        flecha(ax, (x, 2.95), (x, 2.3), color=GRAY, lw=1.2)
    guardar(fig, "grafo-backprop")


def entropia():
    fig, ax = plt.subplots(figsize=(7, 4.6))
    p = np.linspace(0.005, 1, 400)
    ax.plot(p, -np.log(p), color=BLUE, lw=2.6)
    for q, dx, dy in ((0.9, -0.05, 0.42), (0.5, 0.03, 0.16), (0.1, 0.03, 0.16), (0.01, 0.03, 0.16)):
        ax.plot(q, -np.log(q), "o", color=ORANGE, ms=9, mec="white")
        ax.text(q + dx, -np.log(q) + dy, f"p = {q}:  {-np.log(q):.2f}", fontsize=13)
    ax.set(xlabel="probabilidad que la red le da a la clase correcta", ylabel="pérdida  −ln p", xlim=(0, 1.02), ylim=(0, 5.3))
    guardar(fig, "entropia-cruzada")


def softmax():
    s = np.array([2.0, 1.0, 0.1])
    e = np.exp(s)
    fig, ejes = plt.subplots(1, 3, figsize=(12.5, 3.6))
    for ax, (t, v, f) in zip(ejes, [("logits  s", s, "{:.1f}"), ("eˢ  (todos positivos)", e, "{:.2f}"),
                                    ("dividir por la suma:  p", e / e.sum(), "{:.2f}")]):
        ax.bar(["gato", "perro", "ave"], v, color=BLUE, width=0.55)
        for i, x in enumerate(v):
            ax.text(i, x + v.max() * 0.03, f.format(x), ha="center", fontsize=14)
        ax.set(title=t, yticks=[], ylim=(0, v.max() * 1.15))
        ax.spines["left"].set_visible(False)
        ax.tick_params(length=0, labelcolor=INK)
    guardar(fig, "softmax")


# --------------------------------------------------------------------------- con entrenamiento
def red(torch, *tam, activacion=True):
    capas = []
    for a, b in zip(tam, tam[1:]):
        capas += [torch.nn.Linear(a, b)] + ([torch.nn.ReLU()] if activacion else [])
    return torch.nn.Sequential(*(capas[:-1] if activacion else capas))


def sin_activacion():
    import torch
    torch.manual_seed(0)
    x = torch.linspace(-3, 3, 60)[:, None]
    y = torch.sin(1.5 * x) + 0.1 * torch.randn_like(x)
    fig, ejes = plt.subplots(1, 2, figsize=(11.5, 4), sharey=True)
    for ax, act, titulo in zip(ejes, (False, True), ("3 capas lineales, sin activación", "las mismas 3 capas, con ReLU")):
        torch.manual_seed(1)
        f = red(torch, 1, 32, 32, 1, activacion=act)
        opt = torch.optim.Adam(f.parameters(), lr=0.01)
        for _ in range(1500):
            opt.zero_grad()
            ((f(x) - y) ** 2).mean().backward()
            opt.step()
        ax.scatter(x, y, color=INK, s=18)
        ax.plot(x, f(x).detach(), color=BLUE, lw=3)
        ax.set(title=titulo, xlabel="x")
    ejes[0].set_ylabel("y")
    guardar(fig, "sin-activacion")


def mnist():
    import torch
    import torchvision
    tr = torchvision.datasets.MNIST(DATA, train=True, download=True)
    va = torchvision.datasets.MNIST(DATA, train=False, download=True)
    return torch, [(d.data.float().flatten(1) / 255, d.targets) for d in (tr, va)]


def muestra(datos):
    torch, ((x, y), _) = datos
    fig, ejes = plt.subplots(2, 6, figsize=(8.4, 3.4))
    for i, ax in enumerate(ejes.flat):
        ax.imshow(x[i].reshape(28, 28), cmap="gray_r")
        ax.set_title(int(y[i]), fontsize=14)
        ax.axis("off")
    guardar(fig, "mnist-muestra")


def curvas(datos):
    """Mismo modelo, optimizador y lote del notebook, con 60 000 y con 500 imágenes."""
    torch, ((x, y), (xv, yv)) = datos
    perdida = torch.nn.functional.cross_entropy
    fig, ejes = plt.subplots(2, 2, figsize=(12.5, 6.6), sharex=True, sharey="row")
    for col, n in enumerate((60000, 500)):
        torch.manual_seed(0)
        f = red(torch, 784, 512, 512, 10)
        opt = torch.optim.Adam(f.parameters())
        h = []
        for _ in range(15):
            lt = at = 0
            for lote in torch.randperm(n).split(64):
                s = f(x[lote])
                p = perdida(s, y[lote])
                opt.zero_grad()
                p.backward()
                opt.step()
                lt += p.item() * len(lote)
                at += (s.argmax(1) == y[lote]).sum().item()
            with torch.no_grad():
                s = f(xv)
            h.append((lt / n, perdida(s, yv).item(), at / n, (s.argmax(1) == yv).float().mean().item()))
        h = np.array(h)
        print(n, "imágenes, última época:", h[-1].round(3), "mejor época:", h[:, 1].argmin() + 1)
        ep = range(1, len(h) + 1)
        for fila, nombre in ((0, "pérdida"), (1, "exactitud")):
            ax = ejes[fila, col]
            ax.plot(ep, h[:, 2 * fila], color=BLUE, label="entrenamiento")
            ax.plot(ep, h[:, 2 * fila + 1], color=ORANGE, label="validación")
            ax.grid(axis="y", color=LIGHT, lw=0.7)
            if col == 0:
                ax.set_ylabel(nombre)
        ejes[0, col].set_title(f"{n:,} imágenes".replace(",", " "))
        ejes[1, col].set_xlabel("época")
    ejes[0, 0].legend(frameon=False)
    fig.tight_layout()
    guardar(fig, "curvas-sobreajuste")


if __name__ == "__main__":
    for f in (reglas_vs_datos, recta, tasas, neurona, activaciones, red_mnist, grafo_backprop, entropia, softmax):
        f()
    if "diagramas" not in sys.argv:
        sin_activacion()
        d = mnist()
        muestra(d)
        curvas(d)
    print("Listo:", OUT)
