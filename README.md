# Graph Theory in Python: Graphic Sequences and Havel–Hakimi

**English** · [Español](README.es.md)

Python implementation that checks whether a sequence of integers is a **graphic sequence** (the degree sequence of a simple graph) using the Havel–Hakimi algorithm and, if it is, builds and draws a matching graph.

## Overview

| Component | What it does |
|---|---|
| `es_secuencia_grafica(secuencia)` | Havel–Hakimi check: the degree sum must be even; then repeatedly sort descending, remove the largest degree *k* and subtract 1 from the next *k* degrees until everything is zero (graphic) or a step fails (not graphic). |
| `GrafoSecuenciaGrados` | Builds a graph from the degree sequence (`crear_grafo`) and renders it (`dibujar_grafo`). |
| `main()` | Reads the sequence from the user and prints the result. |

## Tech stack

Python 3 · NetworkX · Matplotlib

## Getting started

```bash
pip install networkx matplotlib
python grafos.py
```

Example input:

```
Ingrese una secuencia de números separados por comas: 3, 3, 2, 2, 2
```

If the sequence is graphic, the program confirms it and opens a window with the graph.

## Project structure

```
grafos.py   # algorithm, graph construction, drawing and CLI
```

## Author

**Valeria Florez Sarmiento** · [GitHub](https://github.com/valeriaflorezs)
