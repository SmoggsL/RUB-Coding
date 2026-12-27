"""Aufgabe 3 – Breitensuche, Tiefensuche und kürzester Pfad.

Implementieren Sie bfs(), dfs() und shortest_path().
Die Adjazenzliste und die Visualisierung sind bereits vorgegeben.

Falls matplotlib fehlt:
    python -m pip install matplotlib
"""

from collections import deque


GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}


def bfs(graph, start):
    """Gibt die Besuchsreihenfolge als Liste von Knoten zurück."""
    # TODO: Breitensuche implementieren.
    raise NotImplementedError


def dfs(graph, start):
    """Gibt die Besuchsreihenfolge als Liste von Knoten zurück."""
    # TODO: Tiefensuche implementieren.
    # Verarbeiten Sie noch nicht besuchte Nachbarn alphabetisch.
    raise NotImplementedError


def shortest_path(graph, start, target):
    """Gibt den kürzesten Pfad inklusive Start- und Zielknoten zurück.

    Falls kein Pfad existiert, soll eine leere Liste zurückgegeben werden.
    """
    # TODO: Kürzesten Pfad im ungewichteten Graphen bestimmen.
    raise NotImplementedError


# Visualisierung (bereits implementiert)

POSITIONS = {
    "A": (2.1, 0.8),
    "B": (4.8, 1.1),
    "C": (0.3, 2.0),
    "D": (7.0, 0.1),
    "E": (4.0, 3.2),
    "F": (1.5, 3.8),
}


def draw_graph(ax, graph, title, visited=None, path=None):
    """Zeichnet den Graphen und markiert die Besuchsreihenfolge bzw. den Pfad."""
    import matplotlib.pyplot as plt

    if visited is None:
        visited = []
    if path is None:
        path = []

    path_edges = set()
    for i in range(len(path) - 1):
        path_edges.add(frozenset((path[i], path[i + 1])))

    drawn_edges = set()
    for node in graph:
        for neighbor in graph[node]:
            edge = frozenset((node, neighbor))
            if edge in drawn_edges:
                continue
            drawn_edges.add(edge)

            x1, y1 = POSITIONS[node]
            x2, y2 = POSITIONS[neighbor]
            if edge in path_edges:
                color, width = "#d97706", 3
            else:
                color, width = "#999999", 1.2

            ax.plot([x1, x2], [y1, y2], color=color, linewidth=width)

    for node in graph:
        x, y = POSITIONS[node]
        if node in path:
            color = "#fbbf24"
        elif node in visited:
            color = "#80cda7"
        else:
            color = "#add8e6"

        ax.scatter(x, y, s=650, color=color, edgecolor="#555555", zorder=3)
        ax.text(x, y, node, ha="center", va="center",
                fontweight="bold", zorder=4)
        if node in visited:
            number = visited.index(node) + 1
            ax.text(x, y + 0.30, str(number), ha="center",
                    va="bottom", fontsize=10)

    ax.set_title(title)
    ax.set_xlim(-0.4, 7.7)
    ax.set_ylim(-0.5, 4.5)
    ax.set_aspect("equal")
    ax.axis("off")


def visualize_results(graph, bfs_order, dfs_order, path):
    """Stellt die drei Ergebnisse nebeneinander dar."""
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    draw_graph(axes[0], graph, "Breitensuche (BFS)", visited=bfs_order)
    draw_graph(axes[1], graph, "Tiefensuche (DFS)", visited=dfs_order)
    draw_graph(axes[2], graph, "Kürzester Pfad A → F", path=path)
    fig.tight_layout()
    plt.show()


def main():
    bfs_order = bfs(GRAPH, "A")
    dfs_order = dfs(GRAPH, "A")
    path = shortest_path(GRAPH, "A", "F")

    print("Breitensuche:", bfs_order)
    print("Tiefensuche:", dfs_order)
    print("Kürzester Pfad von A nach F:", path)

    visualize_results(GRAPH, bfs_order, dfs_order, path)


if __name__ == "__main__":
    main()
