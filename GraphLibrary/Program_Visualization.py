import math
import matplotlib.pyplot as plt


def visualize_graph(edges, num_vertices, title="Граф"):
    """
    Визуализация неориентированного графа
    Вершины подписаны чуть выше точки
    """

    # список вершин
    vertices = list(range(1, num_vertices + 1))

    # размещение вершин по окружности
    R = 5
    pos = {}

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.set_aspect("equal")
    ax.axis("off")

    for i, v in enumerate(vertices):
        angle = 2 * math.pi * i / num_vertices
        x = R * math.cos(angle)
        y = R * math.sin(angle)
        pos[v] = (x, y)

    # рисуем рёбра (НЕОРИЕНТИРОВАННЫЕ, без стрелок)
    drawn = set()
    for u, v in edges:
        if (u, v) in drawn or (v, u) in drawn:
            continue

        ax.plot(
            [pos[u][0], pos[v][0]],
            [pos[u][1], pos[v][1]],
            color="black",
            linewidth=1.5
        )

        drawn.add((u, v))
        drawn.add((v, u))

    # рисуем вершины и подписи
    for v, (x, y) in pos.items():
        ax.plot(x, y, "o", color="black", markersize=7)

        # подпись ВЫШЕ точки
        ax.text(
            x,
            y + 0.35,          # <<< СМЕЩЕНИЕ ВВЕРХ
            str(v),
            fontsize=14,
            ha="center",
            va="bottom"
        )

    # заголовок
    ax.set_title(title, fontsize=18, pad=20)

    plt.show()