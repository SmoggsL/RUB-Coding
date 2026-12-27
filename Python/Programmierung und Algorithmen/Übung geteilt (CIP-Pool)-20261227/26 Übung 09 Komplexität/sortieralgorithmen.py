"""Sortieralgorithmen aus der Übung der vergangenen Woche."""


def swap_elem(arr, j, k):
    temp = arr[j]
    arr[j] = arr[k]
    arr[k] = temp
    return arr


def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                swap_elem(arr, j, j + 1)
                swapped = True
        if not swapped:
            break  # Beende die Schleife, wenn alles sortiert ist.
    return arr


def insertion_sort(A):
    i = 1
    while i < len(A):
        j = i
        while j > 0 and A[j - 1] > A[j]:
            swap_elem(A, j - 1, j)
            j = j - 1
        i = i + 1
    return A


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    left_half = merge_sort(left_half)
    right_half = merge_sort(right_half)
    return merge(left_half, right_half)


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
    # Iterative Variante aus der Komplexitätsübung.
    width = 1
    while width < len(arr):
        for i in range(0, len(arr), 2 * width):
            left = arr[i:i + width]
            right = arr[i + width:i + 2 * width]
            arr[i:i + len(left) + len(right)] = merge(left, right)
        width *= 2
    return arr


def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = []
    right = []
    middle = []
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)
    # Keine print-Ausgaben: Sie würden die Laufzeitmessung verfälschen.
    return quick_sort(left) + middle + quick_sort(right)


def python_sort(arr):
    return sorted(arr)


if __name__ == '__main__':
    # HEalth check
    algorithms = [bubble_sort, insertion_sort, merge_sort,
                  merge_sort_iterative, quick_sort, python_sort]
    for alg in algorithms:
        for data in ([], [1], [3, 1, 2, 1], [4, 3, 2, 1], [1, 2, 3]):
            assert alg(data.copy()) == sorted(data), alg.__name__
        print(f'{alg.__name__}: OK')
