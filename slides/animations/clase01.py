"""Animaciones Manim para la Clase 01 (búsqueda y juegos).

Render (desde slides/animations/):
    manim -qm clase01.py CarreraFrontera MinimaxBackup PodaAlfaBeta
Los mp4 se copian a slides/media/clase01/ (ver render.sh).
Solo usa Text (sin LaTeX) para que no haga falta una instalación de TeX.
"""
import heapq
from collections import deque

from manim import (BLACK, DOWN, LEFT, ORIGIN, RIGHT, UP, WHITE, Create, FadeIn,
                   FadeOut, Line, Rectangle, Scene, Square, Text, Transform,
                   Triangle, VGroup, Write, config)

config.background_color = WHITE
INK = "#111111"
GRAY = "#888888"
LIGHT = "#d9d9d9"
FRONT = "#9ecae1"   # frontera
EXPL = "#3182bd"    # expandido
PATH = "#e6550d"    # camino final
MUD = "#c7b299"     # terreno caro
MONO = "DejaVu Sans Mono"
SANS = "DejaVu Sans"


def T(s, size=28, color=INK, font=SANS, **kw):
    return Text(s, font_size=size, color=color, font=font, **kw)


# ---------------------------------------------------------------------------
# 1. Carrera de fronteras: BFS vs UCS vs A* sobre la misma grilla
# ---------------------------------------------------------------------------
COLS, ROWS = 13, 9
START, GOAL = (1, 4), (11, 4)
WALLS = {(9, r) for r in (2, 3, 4, 5, 6)}                  # muro corto antes de la meta
MUDS = {(c, r) for c in range(4, 8) for r in range(2, 7)}    # pantano en el centro, cuesta 5


def neighbors(cell):
    c, r = cell
    for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (c + dc, r + dr)
        if 0 <= n[0] < COLS and 0 <= n[1] < ROWS and n not in WALLS:
            yield n


def step_cost(n):
    return 5 if n in MUDS else 1


def run(kind):
    """Devuelve (orden de expansión, camino) para 'bfs', 'ucs' o 'astar'."""
    h = (lambda n: abs(n[0] - GOAL[0]) + abs(n[1] - GOAL[1])) if kind == "astar" else (lambda n: 0)
    parent, g = {START: None}, {START: 0}
    order, done = [], set()
    if kind == "bfs":
        q = deque([START])
        while q:
            u = q.popleft()
            order.append(u)
            if u == GOAL:
                break
            for v in neighbors(u):
                if v not in parent:
                    parent[v] = u
                    q.append(v)
    else:
        pq, tie = [(h(START), 0, START)], 0
        while pq:
            _, _, u = heapq.heappop(pq)
            if u in done:
                continue
            done.add(u)
            order.append(u)
            if u == GOAL:
                break
            for v in neighbors(u):
                ng = g[u] + step_cost(v)
                if ng < g.get(v, 1e9):
                    g[v], parent[v] = ng, u
                    tie += 1
                    heapq.heappush(pq, (ng + h(v), tie, v))
    path, n = [], GOAL
    while n is not None:
        path.append(n)
        n = parent[n]
    return order, path[::-1]


class CarreraFrontera(Scene):
    def build_grid(self, center, size=0.28):
        cells = {}
        group = VGroup()
        for c in range(COLS):
            for r in range(ROWS):
                sq = Square(size, stroke_width=0.6, stroke_color=LIGHT)
                fill = INK if (c, r) in WALLS else (MUD if (c, r) in MUDS else WHITE)
                sq.set_fill(fill, opacity=1)
                sq.move_to(center + RIGHT * (c - COLS / 2 + 0.5) * size + DOWN * (r - ROWS / 2 + 0.5) * size)
                cells[(c, r)] = sq
                group.add(sq)
        s = T("S", 16, WHITE, weight="BOLD").move_to(cells[START])
        gl = T("G", 16, WHITE, weight="BOLD").move_to(cells[GOAL])
        cells[START].set_fill("#31a354", 1)
        cells[GOAL].set_fill("#de2d26", 1)
        return cells, VGroup(group, s, gl)

    def construct(self):
        title = T("Misma grilla, tres fronteras", 34).to_edge(UP)
        legend = T("barro = costo 5    pared = negro", 20, GRAY, font=MONO).next_to(title, DOWN, 0.15)
        self.play(Write(title), FadeIn(legend))
        kinds = [("bfs", "BFS (cola FIFO)"), ("ucs", "UCS (prioridad g)"), ("astar", "A* (prioridad g+h)")]
        panels = []
        for i, (k, name) in enumerate(kinds):
            center = LEFT * 4.6 + RIGHT * 4.6 * i + DOWN * 0.3
            cells, grid = self.build_grid(center)
            label = T(name, 22).next_to(grid, UP, 0.2)
            counter = T("expandidos: 0", 20, font=MONO).next_to(grid, DOWN, 0.2)
            order, path = run(k)
            cost = sum(step_cost(n) for n in path[1:])
            panels.append(dict(cells=cells, grid=grid, label=label, counter=counter,
                               order=order, path=path, cost=cost))
        self.play(*[FadeIn(VGroup(p["grid"], p["label"], p["counter"])) for p in panels])
        self.wait(0.5)

        longest = max(len(p["order"]) for p in panels)
        chunk = 3
        for start in range(0, longest, chunk):
            anims = []
            for p in panels:
                batch = p["order"][start:start + chunk]
                for n in batch:
                    if n not in (START, GOAL):
                        anims.append(p["cells"][n].animate.set_fill(EXPL, 1))
                shown = min(start + chunk, len(p["order"]))
                new_counter = T(f"expandidos: {shown}", 20, font=MONO).move_to(p["counter"])
                anims.append(Transform(p["counter"], new_counter))
            self.play(*anims, run_time=0.12)
        self.wait(0.3)
        anims = []
        for p in panels:
            for n in p["path"][1:-1]:
                anims.append(p["cells"][n].animate.set_fill(PATH, 1))
        self.play(*anims, run_time=1.0)
        notes = VGroup(*[
            T(f"costo del camino: {p['cost']}", 20, font=MONO).next_to(p["counter"], DOWN, 0.12)
            for p in panels
        ])
        self.play(FadeIn(notes))
        msg = T("BFS ignora el costo. UCS y A* encuentran el óptimo; A* expande muchos menos nodos.", 22)
        msg.to_edge(DOWN, buff=0.25)
        self.play(Write(msg))
        self.wait(3)


# ---------------------------------------------------------------------------
# Utilidades para árboles de juego
# ---------------------------------------------------------------------------
LEAVES = [[3, 12, 8], [2, 4, 6], [14, 5, 2]]


def tri(up, size=0.55):
    t = Triangle(color=INK, stroke_width=3).set_fill(WHITE, 1).scale(size)
    if not up:
        t.rotate(3.14159)
    return t


def build_tree():
    root = tri(True, 0.6).move_to(UP * 2.3)
    mins, leaves, edges, leaf_edges = [], [], [], []
    for i in range(3):
        m = tri(False).move_to(RIGHT * (i - 1) * 4.2 + UP * 0.2)
        mins.append(m)
        edges.append(Line(root.get_bottom(), m.get_top(), color=INK, stroke_width=2))
        row = []
        for j, v in enumerate(LEAVES[i]):
            pos = m.get_center() + RIGHT * (j - 1) * 1.25 + DOWN * 2.3
            box = Rectangle(width=0.8, height=0.6, color=INK, stroke_width=2).set_fill(WHITE, 1).move_to(pos)
            txt = T(str(v), 28).move_to(box)
            row.append(VGroup(box, txt))
            leaf_edges.append(Line(m.get_bottom(), box.get_top(), color=INK, stroke_width=2))
        leaves.append(row)
    labels = VGroup(T("MAX", 22, GRAY, font=MONO).move_to(LEFT * 6.3 + UP * 2.3),
                    T("MIN", 22, GRAY, font=MONO).move_to(LEFT * 6.3 + UP * 0.2))
    return root, mins, leaves, edges, leaf_edges, labels


class MinimaxBackup(Scene):
    def construct(self):
        title = T("Minimax: los valores suben por el árbol", 34).to_edge(UP)
        root, mins, leaves, edges, leaf_edges, labels = build_tree()
        self.play(Write(title))
        self.play(Create(VGroup(*edges, *leaf_edges)), FadeIn(root), *[FadeIn(m) for m in mins],
                  FadeIn(labels))
        self.play(*[FadeIn(l) for row in leaves for l in row])
        self.wait(0.5)
        vals = []
        for i, m in enumerate(mins):
            v = min(LEAVES[i])
            j = LEAVES[i].index(v)
            hl = leaves[i][j][0].copy().set_fill(opacity=0).set_stroke(PATH, 6)
            self.play(Create(hl), run_time=0.4)
            lab = T(str(v), 30, weight="BOLD").move_to(m.get_center() + UP * 0.12)
            self.play(Transform(leaves[i][j][1].copy(), lab), run_time=0.6)
            self.add(lab)
            vals.append(v)
            note = T(f"MIN elige {v}", 20, GRAY).next_to(m, RIGHT, 0.2)
            self.play(FadeIn(note), run_time=0.3)
        best = max(vals)
        lab = T(str(best), 34, weight="BOLD").move_to(root.get_center() + DOWN * 0.1)
        self.play(Transform(T(str(best), 30).move_to(mins[vals.index(best)]), lab), run_time=0.8)
        self.add(lab)
        msg = T("MAX elige la jugada cuyo peor caso es el mejor: valor 3", 24).to_edge(DOWN, buff=0.3)
        self.play(Write(msg))
        self.wait(3)


class PodaAlfaBeta(Scene):
    def construct(self):
        title = T("Poda alfa-beta: mismo valor, menos hojas", 34).to_edge(UP)
        root, mins, leaves, edges, leaf_edges, labels = build_tree()
        self.play(Write(title))
        self.play(Create(VGroup(*edges, *leaf_edges)), FadeIn(root), *[FadeIn(m) for m in mins],
                  FadeIn(labels), *[FadeIn(l) for row in leaves for l in row])
        ab = T("α = −∞   β = +∞", 24, font=MONO).next_to(root, RIGHT, 0.4)
        self.play(FadeIn(ab))
        alpha = float("-inf")
        pruned = 0
        for i, m in enumerate(mins):
            v = float("inf")
            for j, leaf in enumerate(LEAVES[i]):
                cur = leaves[i][j][0].copy().set_fill(opacity=0).set_stroke(EXPL, 6)
                self.play(Create(cur), run_time=0.35)
                v = min(v, leaf)
                vtxt = T(f"v = {v}", 20, font=MONO).next_to(m, DOWN + RIGHT, 0.05)
                self.play(FadeIn(vtxt), run_time=0.25)
                if v <= alpha:
                    rest = list(range(j + 1, 3))
                    if rest:
                        why = T(f"{v} ≤ α = {alpha}: MAX nunca vendrá aquí", 22, PATH)
                        why.next_to(m, DOWN, 2.9)
                        self.play(FadeIn(why), run_time=0.4)
                        fades = []
                        for k in rest:
                            fades.append(leaves[i][k].animate.set_opacity(0.2))
                            fades.append(leaf_edges[i * 3 + k].animate.set_stroke(LIGHT))
                            pruned += 1
                        self.play(*fades, run_time=0.8)
                        self.wait(1)
                        self.play(FadeOut(why), run_time=0.3)
                    self.play(FadeOut(vtxt), run_time=0.2)
                    break
                self.play(FadeOut(vtxt), run_time=0.2)
            if i == 1:
                self.add(T("≤ 2", 26, weight="BOLD").next_to(m, LEFT, 0.15))
            else:
                self.add(T(str(int(v)), 26, weight="BOLD").move_to(m.get_center() + UP * 0.12))
            if v > alpha:
                alpha = v
                new_ab = T(f"α = {int(alpha)}   β = +∞", 24, font=MONO).move_to(ab)
                self.play(Transform(ab, new_ab), run_time=0.5)
        self.add(T(str(int(alpha)), 34, weight="BOLD").move_to(root.get_center() + DOWN * 0.1))
        msg = T(f"Valor 3, igual que minimax, con {pruned} hojas sin evaluar", 24).to_edge(DOWN, buff=0.3)
        self.play(Write(msg))
        self.wait(3)
