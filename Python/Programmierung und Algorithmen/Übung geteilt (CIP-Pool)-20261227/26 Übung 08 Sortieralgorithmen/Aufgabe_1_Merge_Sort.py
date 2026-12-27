# Technische Informatik 1 – Aufgabe 1: Iterativer Merge Sort

def plot_stem(arr, title):
    import matplotlib.pyplot as plt
    plt.figure()
    plt.stem(arr, basefmt=' ')
    plt.title(title)
    plt.xlabel('Index')
    plt.ylabel('Wert')
    plt.grid()


# Aufgabe 1 – Iterativer Merge Sort
# Vorgegebene Hilfsfunktion: Zwei sortierte Teillisten zusammenführen.
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort_iterative(arr):
    arr = arr.copy()
    n = len(arr)
    width = 1
    # TODO: Entfernen Sie die folgende Zeile, nachdem Sie alle TODOs gelöst haben.
    raise NotImplementedError("Aufgabe 1: TODOs bearbeiten")
    # TODO 1: Solange width < n ist, gibt es noch Teilbereiche zu verbinden.
    while ...:
        merged_arr = []
        # TODO 2: Schrittweite ergänzen (zwei Teillisten pro Schritt).
        for start in range(0, n, ...):
            # TODO 3: mid liegt width Elemente hinter start; end liegt
            # zwei *width* Elemente hinter start. Beide mit min(..., n) begrenzen.
            mid = ...
            end = ...
            # TODO 4: Linke Teilliste von start bis mid, rechte von mid bis end
            # (jeweils ohne den Endindex). Auch eine leere rechte Liste ist erlaubt.
            left = ...
            right = ...
            # TODO 5: merge(left, right) aufrufen und alle Elemente
            # des Ergebnisses mit extend() an merged_arr anhängen.
        # TODO 6: arr durch merged_arr ersetzen und width verdoppeln.
        pass
    return arr


def main():
    lists = [
        [42, 15, 73, 8, 29, 61, 37, 54, 90, 3],
        [18, 95, 33, 67, 12, 50, 84, 26, 71, 5],
        [59, 21, 88, 46, 7, 32, 79, 14, 63, 40],
    ]
    expected = [
        [3, 8, 15, 29, 37, 42, 54, 61, 73, 90],
        [5, 12, 18, 26, 33, 50, 67, 71, 84, 95],
        [7, 14, 21, 32, 40, 46, 59, 63, 79, 88],
    ]
    for i, arr in enumerate(lists, 1):
        result = merge_sort_iterative(arr)
        print('Eingabe:', arr, '\nErgebnis:', result)
        assert result == expected[i - 1], 'Liste nicht korrekt sortiert'
        plot_stem(result, f'Sortierte Liste {i}')
    for arr, target in [([], []), ([1], [1]), ([4, 2, 4, 1, 3], [1, 2, 3, 4, 4])]:
        assert merge_sort_iterative(arr) == target
    import matplotlib.pyplot as plt
    plt.show()




if __name__ == "__main__":
    main()
