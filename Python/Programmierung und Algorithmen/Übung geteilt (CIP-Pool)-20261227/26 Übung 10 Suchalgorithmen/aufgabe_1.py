"""Aufgabe 1 – Lineare und binäre Suche.

Implementieren Sie die beiden Suchfunktionen und ergänzen Sie main().
Die Funktion measure_time() zur Zeitmessung ist bereits vorgegeben.
"""

import random
import time


def linear_search(arr, target):
    """Gibt den Index von target zurück oder None, falls nicht gefunden."""
    # TODO: Lineare Suche implementieren.
    raise NotImplementedError


def binary_search(arr, target):
    """Sucht target im sortierten Array; Rückgabe: Index oder None."""
    # TODO: Binäre Suche implementieren.
    raise NotImplementedError


def measure_time(search_function, arr, target, repetitions=1):
    """Führt die Suchfunktion aus und misst die mittlere Laufzeit.

    search_function: die zu messende Funktion, z. B. linear_search
    arr: das Array, in dem gesucht wird
    target: der gesuchte Wert
    repetitions: Anzahl der Aufrufe

    Rückgabe: (gefundener Index, mittlere Laufzeit in Sekunden)

    time.perf_counter() liefert einen hochauflösenden Zeitstempel.
    Die Erzeugung des Arrays ist nicht Teil der Zeitmessung.
    """
    if repetitions < 1:
        raise ValueError("Mindestens eine Wiederholung ist erforderlich.")

    start = time.perf_counter()
    for _ in range(repetitions):
        index = search_function(arr, target)
    end = time.perf_counter()

    return index, (end - start) / repetitions


def generate_sorted_array(n):
    """Erzeugt ein sortiertes Array mit zufälligen, eindeutigen Werten."""
    arr = []
    value = 0

    for _ in range(n):
        value += random.randint(1, 10)
        arr.append(value)

    return arr


def main():
    # Verwenden Sie zunächst z. B. n = 1000 zum Testen.
    n = 10_000_000
    arr = generate_sorted_array(n)
    target = random.choice(arr)

    # TODO: Messen Sie die Laufzeit der linearen Suche (1 Aufruf).
    # TODO: Messen Sie die Laufzeit der binären Suche (1000 Aufrufe).
    #       Verwenden Sie jeweils measure_time().

    # TODO: Überprüfen Sie, ob beide Suchalgorithmen den Zielwert
    #       gefunden haben. Geben Sie ggf. eine Fehlermeldung aus.

    # TODO: Geben Sie Zielwert, Index, Laufzeiten und den
    #       Laufzeitvergleich aus.


if __name__ == "__main__":
    main()
