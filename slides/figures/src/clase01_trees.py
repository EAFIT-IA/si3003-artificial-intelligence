"""Figuras de árboles de juego para la Clase 01.

Uso (desde la raíz del repo):
    python slides/figures/src/clase01_trees.py
Genera SVG en slides/figures/clase01/.
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

OUT = Path(__file__).resolve().parents[1] / "clase01"
BLACK, GRAY, LIGHT = "#111111", "#888888", "#cccccc"
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none"})

LEAVES = [[3, 12, 8], [2, 4, 6], [14, 5, 2]]


def triangle(ax, x, y, up, color=BLACK, fill="white", size=0.32):
    if up:
        pts = [(x - size, y - size * 0.8), (x + size, y - size * 0.8), (x, y + size * 0.9)]
    else:
        pts = [(x - size, y + size * 0.8), (x + size, y + size * 0.8), (x, y - size * 0.9)]
    ax.add_patch(Polygon(pts, closed=True, facecolor=fill, edgecolor=color, lw=2, zorder=3))


def leaf_box(ax, x, y, text, color=BLACK):
    ax.text(x, y, text, ha="center", va="center", fontsize=15, color=color, zorder=4,
            bbox=dict(boxstyle="square,pad=0.35", fc="white", ec=color, lw=1.5))


def minimax_tree(path, show_values=True, pruned=False):
    fig, ax = plt.subplots(figsize=(10, 5))
    root = (5, 4)
    mins = [(1.8, 2.3), (5, 2.3), (8.2, 2.3)]
    min_vals = [min(b) for b in LEAVES]
    pruned_leaves = {(1, 1), (1, 2)} if pruned else set()
    for i, (mx, my) in enumerate(mins):
        ax.plot([root[0], mx], [root[1], my], color=BLACK, lw=1.5, zorder=1)
        for j, v in enumerate(LEAVES[i]):
            lx, ly = mx - 0.9 + 0.9 * j, 0.6
            cut = (i, j) in pruned_leaves
            col = LIGHT if cut else BLACK
            ax.plot([mx, lx], [my, ly], color=col, lw=1.5, zorder=1,
                    ls="--" if cut else "-")
            leaf_box(ax, lx, ly, str(v), color=col)
            if cut and j == 1:
                ax.plot([mx + 0.05, mx + 0.75], [my - 0.75, my - 0.5], color=BLACK, lw=3)
        triangle(ax, mx, my, up=False)
        if show_values:
            label = str(min_vals[i])
            if pruned and i == 1:
                label = ""
                ax.text(mx - 0.55, my + 0.1, "≤ 2", ha="right", va="center", fontsize=14,
                        weight="bold")
            ax.text(mx, my + 0.02, label, ha="center", va="center", fontsize=13, zorder=5)
    triangle(ax, *root, up=True, size=0.4)
    if show_values:
        ax.text(root[0], root[1] - 0.05, str(max(min_vals)), ha="center", va="center",
                fontsize=15, weight="bold", zorder=5)
    ax.text(0.1, root[1], "MAX", fontsize=14, family="monospace", color=GRAY, va="center")
    ax.text(0.1, mins[0][1], "MIN", fontsize=14, family="monospace", color=GRAY, va="center")
    if pruned:
        ax.text(5, -0.15, "poda: el MIN del centro ya garantiza ≤ 2 < 3 = α, así que 4 y 6 no se miran",
                ha="center", fontsize=12, color=GRAY)
        ax.text(5.55, 4.05, "α = 3", fontsize=13, family="monospace")
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.4, 4.6)
    ax.axis("off")
    fig.savefig(path, bbox_inches="tight", transparent=True)
    plt.close(fig)


def board(ax, x, y, cells, s=0.6):
    """Dibuja un tablero de triqui de lado 3*s centrado en (x, y)."""
    x0, y0 = x - 1.5 * s, y - 1.5 * s
    for k in (1, 2):
        ax.plot([x0 + k * s] * 2, [y0, y0 + 3 * s], color=BLACK, lw=1.3)
        ax.plot([x0, x0 + 3 * s], [y0 + k * s] * 2, color=BLACK, lw=1.3)
    for idx, c in enumerate(cells):
        if c == " ":
            continue
        r, col = divmod(idx, 3)
        ax.text(x0 + (col + 0.5) * s, y0 + (2.5 - r) * s, c, ha="center", va="center",
                fontsize=13, weight="bold")


def tictactoe_tree(path):
    fig, ax = plt.subplots(figsize=(12, 6.5))
    levels = {
        "root": ((6, 8.2), " " * 9),
        "a": ((2, 5.4), "X" + " " * 8),
        "b": ((6, 5.4), " " * 4 + "X" + " " * 4),
        "c": ((10, 5.4), " X" + " " * 7),
        "b1": ((4.6, 2.6), "O   X    "),
        "b2": ((7.4, 2.6), " O  X    "),
    }
    edges = [("root", "a"), ("root", "b"), ("root", "c"), ("b", "b1"), ("b", "b2")]
    for u, v in edges:
        (x1, y1), _ = levels[u]
        (x2, y2), _ = levels[v]
        ax.plot([x1, x2], [y1 - 1.0, y2 + 1.0], color=GRAY, lw=1.2)
    for (x, y), cells in levels.values():
        board(ax, x, y, cells)
    ax.text(2, 3.7, "⋮", ha="center", fontsize=22, color=GRAY)
    ax.text(10, 3.7, "⋮", ha="center", fontsize=22, color=GRAY)
    ax.text(6, 0.9, "⋮", ha="center", fontsize=22, color=GRAY)
    # terminales
    terms = [(2.8, "+1"), (6, "0"), (9.2, "−1")]
    for x, u in terms:
        ax.text(x, 0.05, f"utilidad {u}", ha="center", fontsize=13, family="monospace",
                bbox=dict(boxstyle="square,pad=0.3", fc="white", ec=BLACK))
    for y, lab in [(8.2, "MAX (X)"), (5.4, "MIN (O)"), (2.6, "MAX (X)"), (0.05, "TERMINAL")]:
        ax.text(-0.4, y, lab, fontsize=12, family="monospace", color=GRAY, va="center")
    ax.set_xlim(-0.6, 11.5)
    ax.set_ylim(-0.6, 9.4)
    ax.axis("off")
    fig.savefig(path, bbox_inches="tight", transparent=True)
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    minimax_tree(OUT / "minimax-tree-leaves.svg", show_values=False)
    minimax_tree(OUT / "minimax-tree.svg", show_values=True)
    minimax_tree(OUT / "alphabeta-tree.svg", show_values=True, pruned=True)
    tictactoe_tree(OUT / "tictactoe-tree.svg")
    print("ok")
