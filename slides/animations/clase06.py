"""Animaciones Manim para la Clase 06 (cómo aprende una red).

Render (desde slides/animations/):
    ./render.sh clase06
Solo usa Text (sin LaTeX) para que no haga falta una instalación de TeX.
"""
import numpy as np
from manim import (DOWN, LEFT, RIGHT, UP, WHITE, Arrow, Axes, Circle, Create, DashedLine, Dot,
                   Ellipse, FadeIn, FadeOut, Line, Scene, Text, TracedPath, Transform, ValueTracker,
                   VGroup, always_redraw, config, linear)

config.background_color = WHITE
INK = "#111111"
GRAY = "#666666"
LIGHT = "#d9d9d9"
BLUE = "#3182bd"
ORANGE = "#e6550d"
SANS = "DejaVu Sans"


def T(s, size=28, color=INK, **kw):
    return Text(s, font_size=size, color=color, font=SANS, **kw)


def num(v, dec=2):
    return f"{v:.{dec}f}".rstrip("0").rstrip(".").replace("-", "−")


# ---------------------------------------------------------------------------
# 1. Un punto baja por la superficie de pérdida mientras su recta se ajusta
# ---------------------------------------------------------------------------
XS, YS = np.array([1.0, 2.0]), np.array([3.0, 5.0])


def mse(m, b):
    return ((m * XS + b - YS) ** 2).mean()


def trayectoria(m=-1.0, b=5.0, lr=0.2, pasos=150):
    camino = [(m, b)]
    for _ in range(pasos):
        e = m * XS + b - YS
        m, b = m - lr * 2 * (e * XS).mean(), b - lr * 2 * e.mean()
        camino.append((m, b))
    return np.array(camino)


class DescensoGradiente(Scene):
    def construct(self):
        camino = trayectoria()
        t = ValueTracker(0)

        def actual():
            v = t.get_value()
            i = min(int(v), len(camino) - 2)
            return camino[i] + (v - i) * (camino[i + 1] - camino[i])

        def error():
            v = mse(*actual())
            return f"= {num(v, 3)}" if v >= 0.001 else "< 0.001"

        estilo = dict(color=GRAY, stroke_width=2, include_ticks=False, tip_width=0.15, tip_height=0.15)
        datos = Axes(x_range=[0, 3], y_range=[0, 7], x_length=5, y_length=5, axis_config=estilo).shift(3.6 * LEFT + 0.4 * DOWN)
        mapa = Axes(x_range=[-2.5, 4.5], y_range=[-1, 6], x_length=5, y_length=5, axis_config=estilo).shift(3.4 * RIGHT + 0.4 * DOWN)
        rotulos = VGroup(
            T("La recta y los datos", 26).next_to(datos, UP, buff=0.25), T("Pérdida para cada (m, b)", 26).next_to(mapa, UP, buff=0.25),
            T("x", 22, GRAY).next_to(datos.x_axis, DOWN, buff=0.1), T("y", 22, GRAY).next_to(datos.y_axis, LEFT, buff=0.1),
            T("m", 22, GRAY).next_to(mapa.c2p(4.5, 0), DOWN, buff=0.15), T("b", 22, GRAY).next_to(mapa.c2p(0, 5.9), LEFT, buff=0.15))

        # Curvas de nivel: L = ½ dᵀ H d alrededor del mínimo (2, 1), con H = [[5, 3], [3, 2]]
        val, vec = np.linalg.eigh(np.array([[5.0, 3.0], [3.0, 2.0]]))
        u = mapa.x_axis.unit_size
        angulo = np.arctan2(vec[1, 0], vec[0, 0])
        niveles = VGroup(*[
            Ellipse(width=2 * u * np.sqrt(2 * c / val[0]), height=2 * u * np.sqrt(2 * c / val[1]),
                    color=BLUE, stroke_width=2, stroke_opacity=0.25 + 0.75 / (1 + 2 * c))
            .rotate(angulo).move_to(mapa.c2p(2, 1)) for c in (0.02, 0.1, 0.25, 0.45)])

        puntos = VGroup(*[Dot(datos.c2p(x, y), color=INK, radius=0.1) for x, y in zip(XS, YS)])

        def recta():
            m, b = actual()
            return Line(datos.c2p(0, b), datos.c2p(3, 3 * m + b), color=BLUE, stroke_width=6)

        def residuos():
            m, b = actual()
            return VGroup(*[DashedLine(datos.c2p(x, y), datos.c2p(x, m * x + b), color=ORANGE, stroke_width=4)
                            for x, y in zip(XS, YS) if abs(m * x + b - y) > 0.08])

        punto = always_redraw(lambda: Dot(mapa.c2p(*actual()), color=ORANGE, radius=0.12))
        huella = TracedPath(punto.get_center, stroke_color=ORANGE, stroke_width=4)
        texto = always_redraw(lambda: T(
            f"paso {int(t.get_value()):3d}     m = {num(actual()[0])}     b = {num(actual()[1])}     MSE {error()}",
            26).to_edge(DOWN, buff=0.25))

        self.play(FadeIn(datos, mapa, rotulos), FadeIn(puntos))
        self.play(Create(niveles), FadeIn(always_redraw(recta), always_redraw(residuos)), FadeIn(punto, texto))
        self.add(huella)
        self.wait(1)
        for i in range(1, 6):
            self.play(t.animate.set_value(i), run_time=0.7)
            self.wait(0.25)
        self.play(t.animate.set_value(150), run_time=7, rate_func=linear)
        self.wait(2)


# ---------------------------------------------------------------------------
# 2. Retropropagación en una red mínima
# ---------------------------------------------------------------------------
class Retropropagacion(Scene):
    NODOS = {"x": -6.0, "z": -3.0, "a": -0.4, "ŷ": 2.6, "L": 5.8}

    def construct(self):
        x, y, lr = 2.0, 3.0, 0.01
        w1, b1, w2, b2 = 0.5, 1.0, -1.0, 3.0
        z = w1 * x + b1
        a = max(z, 0)
        yh = w2 * a + b2
        L = (yh - y) ** 2
        g_y = 2 * (yh - y)
        g_w2, g_b2, g_a = g_y * a, g_y, g_y * w2
        g_z = g_a * (z > 0)
        g_w1, g_b1 = g_z * x, g_z

        circulos = {n: VGroup(Circle(0.45, color=INK, stroke_width=4), T(n, 32)).move_to([px, 0, 0])
                    for n, px in self.NODOS.items()}
        for c in circulos.values():
            c[1].move_to(c[0])
        nombres = list(self.NODOS)
        flechas = VGroup(*[Arrow([self.NODOS[p] + 0.5, 0, 0], [self.NODOS[q] - 0.5, 0, 0], buff=0, color=GRAY,
                                 stroke_width=4, max_tip_length_to_length_ratio=0.12) for p, q in zip(nombres, nombres[1:])])
        ops = VGroup(*[T(s, 20, GRAY).move_to([(self.NODOS[p] + self.NODOS[q]) / 2, -0.35, 0])
                       for s, p, q in zip(("w₁x + b₁", "ReLU", "w₂a + b₂", "(ŷ − y)²"), nombres, nombres[1:])])

        px1 = (self.NODOS["x"] + self.NODOS["z"]) / 2
        px2 = (self.NODOS["a"] + self.NODOS["ŷ"]) / 2
        pesos = {"w₁": (w1, g_w1, px1, 2.3), "b₁": (b1, g_b1, px1, 1.2), "w₂": (w2, g_w2, px2, 2.3), "b₂": (b2, g_b2, px2, 1.2)}
        etiquetas = {n: T(f"{n} = {num(v)}", 26).move_to([px, py, 0]) for n, (v, _, px, py) in pesos.items()}
        meta = T("y = 3", 26).move_to([(self.NODOS["ŷ"] + self.NODOS["L"]) / 2, 1.2, 0])

        def titulo(s, color=INK):
            return T(s, 32, color).to_edge(UP, buff=0.3)

        cab = titulo("1. Hacia adelante: calcular la pérdida", BLUE)
        self.play(FadeIn(*circulos.values(), flechas, ops, *etiquetas.values(), meta))
        self.play(FadeIn(cab))

        valores = {}
        pulso = Dot(circulos["x"].get_center(), color=BLUE, radius=0.13)
        for i, (n, v) in enumerate(zip(nombres, (x, z, a, yh, L))):
            if i:
                self.play(pulso.animate.move_to(circulos[n].get_center() + 0.45 * LEFT), run_time=0.7)
            valores[n] = T(num(v), 30, BLUE).next_to(circulos[n], DOWN, buff=0.35)
            self.play(FadeIn(valores[n]), run_time=0.4)
        self.play(FadeOut(pulso))
        self.wait(1)

        self.play(Transform(cab, titulo("2. Hacia atrás: ¿cuánto cambia L si muevo cada número?", ORANGE)))
        pulso = Dot(circulos["L"].get_center() + 0.45 * LEFT, color=ORANGE, radius=0.13)
        grads = VGroup()

        def grad_nodo(n, v, regla):
            g = VGroup(T(f"dL/d{n} = {num(v)}", 24, ORANGE), T(regla, 18, GRAY)).arrange(DOWN, buff=0.12)
            return g.next_to(valores[n], DOWN, buff=0.3)

        def grad_peso(n):
            _, g, _, _ = pesos[n]
            return T(f"dL/d{n} = {num(g)}", 22, ORANGE).next_to(etiquetas[n], DOWN, buff=0.12)

        for n, v, regla, ps in (("ŷ", g_y, "2(ŷ − y)", ("w₂", "b₂")), ("a", g_a, "(−4) · w₂", ()),
                                ("z", g_z, "4 · 1  (ReLU activa)", ("w₁", "b₁"))):
            self.play(pulso.animate.move_to(circulos[n].get_center() + 0.45 * RIGHT), run_time=0.8)
            nuevo = grad_nodo(n, v, regla)
            grads.add(nuevo)
            self.play(FadeIn(nuevo), run_time=0.5)
            if ps:
                gs = VGroup(*[grad_peso(p) for p in ps])
                grads.add(gs)
                self.play(FadeIn(gs), run_time=0.6)
            self.wait(0.6)
        self.play(FadeOut(pulso))
        self.wait(1.5)

        n1, c1, n2, c2 = (p - lr * g for p, g in ((w1, g_w1), (b1, g_b1), (w2, g_w2), (b2, g_b2)))
        z_ = n1 * x + c1
        a_ = max(z_, 0)
        y_ = n2 * a_ + c2
        self.play(Transform(cab, titulo("3. Un paso con tasa 0.01: la pérdida baja de 4 a " + num((y_ - y) ** 2))),
                  FadeOut(grads))
        self.play(*[Transform(etiquetas[n], T(f"{n} = {num(v)}", 26).move_to(etiquetas[n]))
                    for n, v in (("w₁", n1), ("b₁", c1), ("w₂", n2), ("b₂", c2))])
        self.play(*[Transform(valores[n], T(num(v), 30, BLUE).move_to(valores[n]))
                    for n, v in (("z", z_), ("a", a_), ("ŷ", y_), ("L", (y_ - y) ** 2))])
        self.wait(2.5)
