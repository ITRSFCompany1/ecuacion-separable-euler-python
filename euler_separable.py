"""Ecuación separable y' = -2y, y(0) = 1; Euler en [0, 1], h = 0.2.

Separación: dy/y = -2 dt -> ln|y| = -2t + C -> y(t) = exp(-2t).
La solución nula se excluye por la condición inicial y(0) = 1.
Autor: Oscar Gabriel De Ávila Sánchez.
Solo requiere la biblioteca estándar de Python.
"""

import csv
import math
from pathlib import Path


def f(t, y):
    """Derivada del modelo de decaimiento exponencial."""
    return -2.0 * y


def solucion_exacta(t):
    """Solución del problema de valor inicial."""
    return math.exp(-2.0 * t)


def euler():
    """Devuelve (t, y_euler, y_exacta, error_absoluto) en seis puntos."""
    t_inicial, t_final, h = 0.0, 1.0, 0.2
    y = 1.0
    pasos = round((t_final - t_inicial) / h)
    resultados = []

    for n in range(pasos + 1):
        t = t_inicial + n * h
        exacta = solucion_exacta(t)
        resultados.append((t, y, exacta, abs(exacta - y)))
        if n < pasos:
            # Euler explícito: y_(n+1) = y_n + h * f(t_n, y_n).
            y = y + h * f(t, y)

    return resultados


def main():
    print("Ecuación separable: y' = -2y, y(0) = 1")
    print("Solución exacta: y(t) = exp(-2t)")
    print("Euler explícito: intervalo [0, 1], paso h = 0.2\n")
    print(f"{'t':>5} {'Euler':>12} {'Exacta':>12} {'Error absoluto':>16}")
    print("-" * 48)
    resultados = euler()
    for t, y, exacta, error in resultados:
        print(f"{t:5.1f} {y:12.6f} {exacta:12.6f} {error:16.6f}")

    archivo = Path(__file__).with_name("resultados.csv")
    with archivo.open("w", newline="", encoding="utf-8") as salida:
        escritor = csv.writer(salida)
        escritor.writerow(["t", "y_euler", "y_exacta", "error_absoluto"])
        escritor.writerows(resultados)

    print(f"\ny(1) por Euler = {resultados[-1][1]:.6f}")
    print(f"y(1) exacta    = {resultados[-1][2]:.6f}")
    print(f"Error absoluto = {resultados[-1][3]:.6f}")
    print(f"Tabla guardada en: {archivo.name}")


if __name__ == "__main__":
    main()
