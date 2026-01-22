def incidence_matrix(edges, num_vertices):
    matrix = [[0 for _ in range(len(edges))] for _ in range(num_vertices)]

    for i, (v1, v2) in enumerate(edges):
        matrix[v1 - 1][i] = 1
        matrix[v2 - 1][i] = 1

    return matrix