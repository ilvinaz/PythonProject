def adjacency_matrix(edges, num_vertices):
    matrix = [[0 for _ in range(num_vertices)] for _ in range(num_vertices)]

    for v1, v2 in edges:
        matrix[v1 - 1][v2 - 1] = 1
        matrix[v2 - 1][v1 - 1] = 1

    return matrix