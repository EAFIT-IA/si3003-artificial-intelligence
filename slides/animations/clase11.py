"""Animaciones Manim para la Clase 11 (LLMs).

Render (desde slides/animations/):
    ./render.sh clase11
Solo usa Text (sin LaTeX). Los números salen de cálculos reales sobre un corpus y
unos logits pequeños escritos a mano; no provienen de un LLM.
"""
import math
from collections import Counter

from manim import (DOWN, LEFT, RIGHT, UP, WHITE, FadeIn, FadeOut, Rectangle, Scene, Text, Transform, VGroup, Write,
                   config)

config.background_color = WHITE
INK, GRAY, LIGHT, BLUE, PATH = "#111111", "#777777", "#d9d9d9", "#3182bd", "#e6550d"
MONO, SANS = "DejaVu Sans Mono", "DejaVu Sans"


def T(s, size=28, color=INK, font=SANS, **kw):
    return Text(s, font_size=size, color=color, font=font, **kw)


def softmax(z, temp=1.0):
    m = max(z)
    e = [math.exp((v - m) / temp) for v in z]
    return [v / sum(e) for v in e]


def chip(s, color=INK, fill=WHITE, size=30):
    t = T(s, size, color, font=MONO)
    r = Rectangle(width=t.width + 0.3, height=0.62, color=color, stroke_width=2).set_fill(fill, 1)
    t.move_to(r)
    if not set(s) & set("gjpqy<"):          # misma línea base en todas las fichas
        t.align_to(r, DOWN).shift(UP * 0.18)
    return VGroup(r, t)


def barras(words, probs, center, width=4.2, step=0.62, color=BLUE, best=None):
    """Barras horizontales: etiqueta, barra y valor."""
    g = VGroup()
    for i, (w, p) in enumerate(zip(words, probs)):
        y = center[1] + (len(words) / 2 - 0.5 - i) * step
        bar = Rectangle(width=max(width * p, 0.02), height=0.42, stroke_width=0)
        bar.set_fill(PATH if i == best else color, 1)
        bar.move_to([center[0] + bar.width / 2, y, 0])
        lab = T(w, 26)
        lab.move_to([center[0] - 0.25 - lab.width / 2, y, 0])
        val = T(f"{p:.2f}", 22, GRAY, font=MONO)
        val.move_to([center[0] + bar.width + 0.2 + val.width / 2, y, 0])
        g.add(VGroup(lab, bar, val))
    return g


# ---------------------------------------------------------------------------
# 1. Bucle de generación
# ---------------------------------------------------------------------------
PASOS = [  # (candidatos, logits ilustrativos, índice elegido)
    (["duerme", "come", "salta", "ladra"], [2.2, 1.7, 0.9, -1.0], 0),
    (["en", "todo", "sobre", "azul"], [2.4, 1.2, 1.0, -1.2], 0),
    (["el", "la", "su", "dos"], [2.1, 1.9, 0.8, -0.8], 0),
    (["sofá", "tapete", "techo", "lunes"], [3.0, 2.4, 1.6, -1.5], 1),
    (["<fin>", "rojo", "y", "duerme"], [2.3, 1.1, 0.7, -1.4], 0),
]


class BucleSiguienteToken(Scene):
    def construct(self):
        title = T("Generar texto = predecir, elegir, agregar, repetir", 34).to_edge(UP)
        self.play(Write(title))
        seq = VGroup(chip("El"), chip("gato")).arrange(RIGHT, buff=0.15).move_to(UP * 2.1).to_edge(LEFT, buff=0.7)
        self.play(FadeIn(seq))
        model = VGroup(Rectangle(width=2.6, height=1.3, color=INK).set_fill(INK, 1), T("LLM", 36, WHITE, weight="BOLD"))
        model.move_to(LEFT * 4.6 + DOWN * 0.7)
        self.play(FadeIn(model))
        head = T("P(siguiente token | contexto)", 24, GRAY).move_to(RIGHT * 1.6 + UP * 1.0)
        self.play(FadeIn(head))
        for n, (words, z, k) in enumerate(PASOS):
            fast = n > 1
            copia = seq.copy()
            self.play(copia.animate.scale(0.3).move_to(model), run_time=0.5 if fast else 0.9)
            self.remove(copia)
            g = barras(words, softmax(z), RIGHT * 0.4 + DOWN * 0.7, width=6)
            self.play(FadeIn(g, shift=RIGHT * 0.3), run_time=0.4 if fast else 0.7)
            self.wait(0.3 if fast else 0.8)
            self.play(g[k][1].animate.set_fill(PATH, 1), run_time=0.3)
            nuevo = chip(words[k], PATH).next_to(seq, RIGHT, 0.15)
            self.play(Transform(g[k][0].copy(), nuevo), run_time=0.6)
            self.add(nuevo)
            seq.add(nuevo)
            self.wait(0.2)
            self.play(FadeOut(g), run_time=0.3)
        msg = T("Se detiene al elegir el token especial de fin", 26).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(head), Write(msg))
        self.wait(3)
        self.clear()
        self.add(title, seq, model, msg)
        self.wait(0.1)


# ---------------------------------------------------------------------------
# 2. Temperatura
# ---------------------------------------------------------------------------
class Temperatura(Scene):
    WORDS = ["sofá", "tapete", "techo", "jardín", "carro", "lunes"]
    Z = [3.0, 2.4, 1.6, 1.0, 0.2, -1.5]

    def construct(self):
        title = T("La temperatura cambia la forma, no el orden", 34).to_edge(UP)
        ctx = T("«El gato duerme en el ___»", 28, GRAY).next_to(title, DOWN, 0.25)
        self.play(Write(title), FadeIn(ctx))
        c = LEFT * 1.6 + DOWN * 0.55

        def estado(temp):
            return barras(self.WORDS, softmax(self.Z, temp), c, width=6.2, step=0.68)

        def rotulo(temp):
            return T(f"T = {temp:.1f}", 40, PATH, font=MONO).move_to(LEFT * 5.2 + DOWN * 0.55)

        g, lab = estado(1.0), rotulo(1.0)
        self.play(FadeIn(g), FadeIn(lab))
        self.wait(1)
        notas = {0.2: "T baja: casi siempre gana el más probable", 3.0: "T alta: hasta «lunes» tiene oportunidad",
                 1.0: "T = 1: la distribución que aprendió el modelo"}
        nota = None
        actual = 1.0
        for destino in (0.2, 3.0, 1.0):
            n = 14
            for i in range(1, n + 1):
                t = actual * (destino / actual) ** (i / n)
                self.play(Transform(g, estado(t)), Transform(lab, rotulo(t)), run_time=0.14)
            actual = destino
            nueva = T(notas[destino], 28).to_edge(DOWN, buff=0.45)
            self.play(*([FadeOut(nota)] if nota else []), FadeIn(nueva), run_time=0.4)
            nota = nueva
            self.wait(1.8)
        self.wait(1.5)


# ---------------------------------------------------------------------------
# 3. Byte-pair encoding
# ---------------------------------------------------------------------------
CORPUS = {"casa": 5, "cosa": 4, "casado": 3, "caso": 2}


def mejor_par(corpus):
    c = Counter()
    for simbolos, n in corpus.items():
        for par in zip(simbolos, simbolos[1:]):
            c[par] += n
    m = max(c.values())
    return min(p for p, v in c.items() if v == m), m


def fusionar(simbolos, par):
    out, i = [], 0
    while i < len(simbolos):
        if tuple(simbolos[i:i + 2]) == par:
            out.append(par[0] + par[1])
            i += 2
        else:
            out.append(simbolos[i])
            i += 1
    return tuple(out)


class FusionBPE(Scene):
    def filas(self, corpus, resaltar=None):
        g = VGroup()
        for r, (s, n) in enumerate(corpus.items()):
            y = 1.35 - 0.95 * r
            fila = VGroup(*[chip(x, PATH if x == resaltar else INK, size=32) for x in s]).arrange(RIGHT, buff=0.1)
            fila.move_to([-5.6 + fila.width / 2, y, 0])
            cnt = T(f"× {n}", 28, GRAY, font=MONO).move_to([-0.6, y, 0])
            g.add(VGroup(fila, cnt))
        return g

    def construct(self):
        title = T("Byte-pair encoding: fusionar el par más frecuente", 34).to_edge(UP)
        self.play(Write(title))
        corpus = {tuple(w): n for w, n in CORPUS.items()}
        g = self.filas(corpus)
        self.play(FadeIn(g))
        head = T("Fusiones aprendidas", 26, GRAY).move_to(RIGHT * 3.6 + UP * 2.0)
        self.play(FadeIn(head))
        self.wait(0.6)
        for k in range(3):
            par, n = mejor_par(corpus)
            nota = T(f"par más frecuente: «{par[0]}» + «{par[1]}», {n} veces", 28, PATH).to_edge(DOWN, buff=0.6)
            self.play(FadeIn(nota))
            self.wait(1)
            corpus = {fusionar(s, par): c for s, c in corpus.items()}
            nuevo = self.filas(corpus, par[0] + par[1])
            regla = T(f"{k + 1}.  {par[0]} + {par[1]} → {par[0]}{par[1]}", 30, font=MONO)
            regla.move_to([1.9 + regla.width / 2, 1.2 - 0.75 * k, 0])
            self.play(FadeOut(g), FadeIn(nuevo), FadeIn(regla), run_time=0.8)
            g = nuevo
            self.wait(1.2)
            self.play(FadeOut(nota), run_time=0.3)
        msg = T("Lo frecuente queda en pocos tokens; lo raro se parte en pedazos", 28).to_edge(DOWN, buff=0.6)
        self.play(Write(msg))
        self.wait(3)
