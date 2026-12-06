"""Comparación reproducible del tiempo de CPU."""

from statistics import median
from time import process_time_ns

from presion_hidraulica import optimizado, original


def medir(funcion):
    """Mediana de nueve ensayos con 200 muestras."""
    tiempos = []
    for _ in range(9):
        historial = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000
        inicio = process_time_ns()
        for lectura in [4.9, 5.1] * 100:
            historial, _ = funcion(historial, lectura)
        tiempos.append((process_time_ns() - inicio) / 1e6)
    return median(tiempos)


if __name__ == '__main__':
    antes, despues = medir(original), medir(optimizado)
    print(f'Original: {antes:.4f} ms')
    print(f'Optimizado: {despues:.4f} ms')
    print(f'Reduccion: {100 * (1 - despues / antes):.2f}%')
