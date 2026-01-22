def composition(edges1, num_vertices1, edges2, num_vertices2):
    if num_vertices1 != num_vertices2:
        raise ValueError("Графы должны иметь одинаковое число вершин")

    num_vertices = num_vertices1
    edges = []

    for u, w1 in edges1:
        for w2, v in edges2:
            if w1 == w2 and u != v:
                if (u, v) not in edges and (v, u) not in edges:
                    edges.append((u, v))

    return edges, num_vertices