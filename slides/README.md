# Diapositivas (Quarto + Reveal.js)

Desde la Clase 01 las diapositivas se escriben en **Quarto** (`claseNN.qmd`) y se publican como presentaciones Reveal.js en GitHub Pages:
`https://eafit-ia.github.io/si3003-artificial-intelligence/slides/claseNN.html`.

Las diapositivas remark.js de 2026-2 (`clase00.md`, `index.html`, `css/`, `serve.py`) siguen aquí por ahora y en la rama [`2026-2`](https://github.com/eafit-ia/si3003-artificial-intelligence/tree/2026-2/slides).

## Estructura

| Ruta | Qué es |
|---|---|
| `_quarto.yml` | Configuración común: tema, logo, pie de página, KaTeX local |
| `theme/eafit.scss` | Identidad visual EAFIT (portada del `css/style.css` de remark) |
| `claseNN.qmd` | Una presentación por clase |
| `figures/claseNN/` | Figuras de la clase (la mayoría reutilizadas de 2026-2) |
| `figures/src/` | Scripts que generan figuras nuevas (matplotlib) |
| `animations/claseNN.py` | Escenas Manim de la clase |
| `media/claseNN/` | Videos mp4 renderizados que usan las diapositivas |
| `assets/` | Logo y KaTeX vendorizados (funciona sin internet) |

## Ver y editar en local

```bash
cd slides
quarto preview clase01.qmd     # recarga al guardar
quarto render                  # genera _site/ (no se versiona)
```

Exportar a PDF: abrir la presentación con `?print-pdf` al final de la URL e imprimir a PDF desde Chrome.

## Clases nuevas

1. Copia `clase01.qmd` como `claseNN.qmd` y crea `figures/claseNN/`.
2. Secciones: `# Título {.divider}`. Notas del profesor: bloque `::: {.notes}`.
   Cajas: `::: {.question}` (pregunta para la clase) y `::: {.key}` (idea clave).
   Columnas: `:::: {.columns}` con `::: {.column width="50%"}`.
3. Videos: `{{< video media/claseNN/Escena.mp4 width="1000" >}}`.

## Animaciones Manim

```bash
pip install manim          # no necesita LaTeX: las escenas usan solo Text
cd slides/animations
./render.sh clase01        # renderiza a 1080p y copia los mp4 a ../media/clase01/
```

## Publicación

El workflow `.github/workflows/slides.yml` renderiza todas las `clase*.qmd` en cada push a `main` que toque `slides/` y publica en GitHub Pages.
Requisito único: en GitHub, **Settings → Pages → Source = GitHub Actions**.
