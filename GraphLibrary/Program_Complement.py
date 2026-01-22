def complement(edges, num_vertices):
    complement_edges = []

    for i in range(1, num_vertices + 1):
        for j in range(i + 1, num_vertices + 1):
            if (i, j) not in edges and (j, i) not in edges:
                complement_edges.append((i, j))

    return complement_edges, num_vertices