"""Aufgabe 2 - Analyse der Speicherkomplexität.

Bearbeiten Sie die TODOs in aufgabe_2a(). Die Mess- und Plotfunktionen
sind bereits implementiert. Die Messung erfasst den maximalen zusätzlich
belegten, von tracemalloc erfassten Python-Speicher in KiB (1 KiB = 1024 Byte).
Die Eingabeliste selbst wird nicht mitgezählt. Es handelt sich nicht um
eine Messung des gesamten Arbeitsspeichers des Python-Prozesses.
"""
import random
import tracemalloc
import matplotlib.pyplot as plt
from sortieralgorithmen import (
    bubble_sort, insertion_sort, merge_sort, merge_sort_iterative,
    quick_sort, python_sort,
)


def measure_additional_memory(sort_func, arr):
    """Misst den maximalen zusätzlichen Python-Speicherbedarf in KiB.

    Die Kopie wird vor Messbeginn angelegt, damit jeder Algorithmus
    dieselbe Eingabe erhält und die Kopie nicht mitgezählt wird.
    Auch eine neu erzeugte Ergebnisliste zählt zum gemessenen Speicher.
    """
    test_data = arr.copy()
    tracemalloc.start()
    try:
        result = sort_func(test_data)
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return peak / 1024


def plot_memory(sizes, results):
    """Visualisiert den gemessenen Speicherbedarf aller Algorithmen."""
    plt.figure(figsize=(10, 6))
    for name, values in results.items():
        plt.plot(sizes, values, marker='x', label=name)
    plt.xlabel('Eingabegröße (n)')
    plt.ylabel('Maximaler zusätzlicher Python-Speicher (KiB)')
    plt.title('Aufgabe 2a - Vergleich des Speicherbedarfs')
    plt.xscale('log')
    plt.yscale('symlog', linthresh=0.01)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()


def aufgabe_2a():
    # Speichermessungen verlangsamen die Ausführung. Beginnen Sie klein.
    sizes = [100, 500, 1000, 2000, 5000]
    algorithms = {
        'Bubble Sort': bubble_sort,
        # TODO 1: Ergänzen Sie die übrigen fünf Implementierungen.
    }
    results = {name: [] for name in algorithms}

    for n in sizes:
        print(f'2a: n = {n}', flush=True)
        # TODO 2: Erzeugen Sie eine Liste mit n zufälligen ganzen Zahlen.
        arr = ...
        for name, algorithm in algorithms.items():
            # TODO 3: Messen Sie den Speicherbedarf mit
            # measure_additional_memory().
            memory = ...
            # TODO 4: Speichern Sie memory in der Ergebnisliste für name.
            ...
    plot_memory(sizes, results)


def main():
    random.seed(42)
    aufgabe_2a()
    plt.show()


if __name__ == '__main__':
    main()
