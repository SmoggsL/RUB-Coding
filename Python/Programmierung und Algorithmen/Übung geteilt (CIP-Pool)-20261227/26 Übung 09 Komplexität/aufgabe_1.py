"""Aufgabe 1 - Analyse der Zeitkomplexität.

Die Sortieralgorithmen sowie die Mess- und Plotfunktionen sind vorgegeben.
Bearbeiten Sie die TODOs in aufgabe_1a(), aufgabe_1b() und aufgabe_1c().
Im Hauptprogramm können Sie die Teilaufgaben einzeln aktivieren.
Beginnen Sie mit kleinen Listen und erhöhen Sie die Eingabegröße schrittweise.
"""
import random
import time
import matplotlib.pyplot as plt
from sortieralgorithmen import (
    bubble_sort, insertion_sort, merge_sort, merge_sort_iterative,
    quick_sort, python_sort,
)


def measure_sort_time(sort_func, arr):
    """Misst die Laufzeit in Sekunden; das Kopieren zählt nicht zur Messung.

    Jeder Algorithmus erhält eine eigene Kopie derselben Eingabeliste,
    da manche Sortieralgorithmen die Liste direkt verändern.
    """
    test_data = arr.copy()
    start = time.perf_counter()
    sort_func(test_data)
    return time.perf_counter() - start


def plot_runtime(sizes, results, title):
    """Zeichnet eine Kurve pro Eintrag im Dictionary results."""
    plt.figure(figsize=(10, 6))
    for name, times in results.items():
        plt.plot(sizes, times, label=name, marker='x')
    plt.xlabel('Eingabegröße (n)')
    plt.ylabel('Laufzeit (s)')
    plt.title(title)
    plt.yscale('log')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()


def aufgabe_1a():
    """Vergleichen Sie alle sechs Sortierimplementierungen."""
    sizes = [100, 500, 1000, 5000, 10000]
    algorithms = {
        'Bubble Sort': bubble_sort,
        # TODO 1: Ergänzen Sie die übrigen fünf Implementierungen.
    }
    results = {name: [] for name in algorithms}

    for n in sizes:
        print(f'1a: n = {n}', flush=True)
        # TODO 2: Erzeugen Sie eine Liste mit n zufälligen ganzen Zahlen.
        # Tipp: random.randint(a, b) liefert eine Zahl zwischen a und b.
        arr = ...
        for name, algorithm in algorithms.items():
            # TODO 3: Messen Sie die Laufzeit mit measure_sort_time().
            runtime = ...
            # TODO 4: Fügen Sie runtime zur Ergebnisliste für name hinzu.
            # Tipp: Eine Liste lässt sich mit append() erweitern.
            ...
    plot_runtime(sizes, results, 'Aufgabe 1a - Vergleich der Sortieralgorithmen')


def aufgabe_1b():
    """Untersuchen Sie Bubble Sort für drei Eingabereihenfolgen."""
    sizes = [100, 500, 1000, 5000, 10000]
    results = {'Best Case': [], 'Zufällige Eingabe': [], 'Worst Case': []}

    for n in sizes:
        print(f'1b: n = {n}', flush=True)
        # TODO 1: Erzeugen Sie eine aufsteigend sortierte Liste.
        best_case = ...
        # TODO 2: Erzeugen Sie eine zufällige Permutation derselben Werte.
        # Tipp: random.sample(population, k) zieht k Werte ohne Zurücklegen.
        average_case = ...
        # TODO 3: Erzeugen Sie eine absteigend sortierte Liste derselben Werte.
        worst_case = ...
        # TODO 4: Messen Sie die Laufzeit von Bubble Sort für alle drei
        # Listen und speichern Sie die Ergebnisse unter dem passenden Schlüssel.
        ...
    plot_runtime(sizes, results, 'Aufgabe 1b - Bubble Sort')


def aufgabe_1c():
    """Wiederholen Sie die Untersuchung für rekursiven Merge Sort."""
    # TODO: Nutzen Sie Aufgabe 1b als Ausgangspunkt.
    # Erzeugen Sie dieselben drei Eingabeszenarien, messen und sammeln
    # Sie die Laufzeiten von merge_sort und visualisieren Sie die Ergebnisse.
    # Verwenden Sie die Bezeichnungen "Aufsteigend sortiert", "Zufällig"
    # und "Absteigend sortiert": Diese sind für Merge Sort nicht automatisch
    # Best, Average und Worst Case.
    pass


def main():
    random.seed(42)  # Reproduzierbare zufällige Eingaben
    # Aktivieren Sie die jeweilige Teilaufgabe nach Bearbeitung ihrer TODOs.
    aufgabe_1a()
    # aufgabe_1b()
    # aufgabe_1c()
    plt.show()


if __name__ == '__main__':
    main()
