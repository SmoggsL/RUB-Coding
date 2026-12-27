"""Aufgabe 2 – Suche im binären Suchbaum.

Die Klasse Node und ein Beispielbaum sind vorgegeben.
Implementieren Sie die drei Suchfunktionen.
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def search_tree(root, value):
    """Gibt True zurück, falls value im Baum vorkommt, sonst False."""
    # TODO: Suche im binären Suchbaum implementieren.
    raise NotImplementedError


def range_search(root, low, high):
    """Gibt alle Knotenwerte im inklusiven Intervall [low, high] zurück."""
    # TODO: Bereichssuche implementieren.
    raise NotImplementedError


def find_lowest_common_ancestor(root, value1, value2):
    """Gibt den Wert des tiefsten gemeinsamen Vorfahren zurück.

    Für diese Aufgabe dürfen Sie annehmen, dass beide Werte vorkommen.
    Ein Knoten kann auch sein eigener Vorfahre sein.
    """
    # TODO: Tiefsten gemeinsamen Vorfahren bestimmen.
    raise NotImplementedError


def create_tree():
    r"""Erstellt den vorgegebenen Beispielbaum.

                  18
                /    \
               8      30
              / \    /  \
             3  12  24   36
                 \  /
                 15 21
    """
    root = Node(18)
    root.left = Node(8)
    root.right = Node(30)
    root.left.left = Node(3)
    root.left.right = Node(12)
    root.left.right.right = Node(15)
    root.right.left = Node(24)
    root.right.left.left = Node(21)
    root.right.right = Node(36)
    return root


def main():
    root = create_tree()

    print("Suche nach 15:", search_tree(root, 15))
    print("Suche nach 17:", search_tree(root, 17))
    print("Werte im Bereich [10, 25]:", range_search(root, 10, 25))
    print("Gemeinsamer Vorfahre von 3 und 15:",
          find_lowest_common_ancestor(root, 3, 15))


if __name__ == "__main__":
    main()
