def add_vertex(edges, num_vertices):
    return edges, num_vertices + 1


def remove_vertex(edges, num_vertices, vertex):
    new_edges = []

    for v1, v2 in edges:
        if v1 != vertex and v2 != vertex:
            new_edges.append((v1, v2))

    return new_edges, num_vertices - 1