# Technische Informatik 1 – Übung Geteilt

# Aufgabe 3 – Auftragsverwaltung einer Produktionsanlage
# (Auftrags-ID, Priorität, Bearbeitungsdauer in Minuten)
# Reihenfolge der Liste = Eingangsreihenfolge; 1 = höchste Priorität.
orders = [
    ('A01', 2, 12),
    ('A02', 2, 8),
    ('A03', 1, 10),
    ('A04', 3, 5),
    ('A05', 2, 7),
    ('A06', 2, 6),
    ('A07', 1, 4),
]


def selection_sort_orders(orders):
    """Vorgegebener Selection Sort; vergleicht nur die Priorität."""
    arr = orders.copy()
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j][1] < arr[min_idx][1]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def insertion_sort_orders(orders):
    arr = orders.copy()
    for i in range(1, len(arr)):
        j = i
        # TODO 1: Solange j > 0 und die Priorität links größer ist,
        #         die beiden vollständigen Auftrags-Tupel tauschen.
        # TODO 2: j nach jedem Tausch um 1 verringern.
        # Bei gleicher Priorität darf nicht getauscht werden.
        raise NotImplementedError('Aufgabe 3b: innere Schleife ergänzen')
    return arr


def print_schedule(orders):
    """Vorgegebene Ausgabe des Ablaufplans; keine Leerlaufzeiten."""
    start = 0
    print('Auftrag  Priorität  Start [min]  Ende [min]')
    for order_id, priority, duration in orders:
        end = start + duration
        print(f'{order_id:7} {priority:9} {start:12} {end:11}')
        start = end


def main():
    print("3a – Selection Sort")
    print_schedule(selection_sort_orders(orders))
    print("\n3b/c – Insertion Sort und Vergleich")
    try:
        result = insertion_sort_orders(orders)
    except NotImplementedError as exc:
        print(exc)
        return
    print_schedule(result)
    # Vorgegebener Test: korrekte Priorität und FIFO-Reihenfolge.
    assert result == [orders[i] for i in (2, 6, 0, 1, 4, 5, 3)]
    print("\n3d – Neuer Auftrag A08")
    new_order = ("A08", 1, 4)
    # TODO 3: Erstellen Sie eine Kopie von result und hängen Sie
    # new_order am Ende an. Sortieren Sie erneut mit Insertion Sort.
    # TODO 4: Geben Sie den aktualisierten Plan mit print_schedule aus.


if __name__ == "__main__":
    main()
