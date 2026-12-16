# 🔗 Python Graph Theory: Secuencia Gráfica y Havel-Hakimi

[English](README.md) · **Español**

Este repositorio contiene la implementación en Python de algoritmos fundamentales de la **Teoría de Grafos**. El proyecto se centra en determinar si una secuencia de números enteros dada es una **Secuencia Gráfica** y, en caso afirmativo, construir y visualizar el grafo correspondiente.

El proyecto es una prueba de concepto sólida sobre la aplicación de algoritmos discretos y la visualización de estructuras complejas.

## ✨ Algoritmos y Componentes Clave

| Componente | Función Técnica | Lógica Implementada |
| :--- | :--- | :--- |
| **Algoritmo Central** | **Verificación de Secuencia Gráfica** | Implementación del criterio Havel-Hakimi (o similar) para determinar si la suma de grados es par y si la secuencia es susceptible de formar un grafo. |
| **Modelado** | **Creación de Grafo** | La clase `GrafoSecuenciaGrados` construye el grafo utilizando los grados de la secuencia de entrada. |
| **Visualización** | **NetworkX y Matplotlib** | Se utiliza `networkx` para la representación de nodos y aristas y `matplotlib` para renderizar el grafo de forma clara y profesional. |

## 💻 El Algoritmo Havel-Hakimi (Lógica Principal)

La función `es_secuencia_grafica(secuencia)` es el núcleo del proyecto. Sigue la lógica clave para la verificación:

1.  **Suma Par:** Verifica que la suma total de los grados sea par (Condición necesaria).
2.  **Reducción:** Itera repetidamente ordenando la secuencia de forma descendente y eliminando un grado, restando uno a los siguientes $k$ elementos, hasta que todos los grados sean cero.
3.  **Resultado:** Si la secuencia se reduce exitosamente a ceros, es gráfica; en caso contrario, no lo es.

## 🚀 Ejecución Local

### Requisitos

Asegúrate de tener Python 3.x y las librerías necesarias:

```bash
pip install networkx matplotlib
```

### Cómo Ejecutar

El script toma la secuencia de grados como entrada del usuario:

```bash
python grafos.py
```

**Ejemplo de Entrada:**

```
Ingrese una secuencia de números separados por comas: 3, 3, 2, 2, 2
```

Si la secuencia es gráfica, el programa mostrará la confirmación y la ventana emergente de la visualización del grafo.

## 📂 Archivos Clave

  * `grafos.py`: Contiene la lógica del algoritmo de verificación y las clases para la construcción y dibujo del grafo.
  * `main()`: Maneja la interacción con el usuario.
