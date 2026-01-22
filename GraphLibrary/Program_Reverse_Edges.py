def reverse_edges(edges):
    reversed_edges = []

    for v1, v2 in edges:
        reversed_edges.append((v2, v1))

    return reversed_edges