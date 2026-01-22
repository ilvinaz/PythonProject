def from_matrix(matrix, matrix_type):
    edges = []

    if matrix_type == "adjacency":
        num_vertices = len(matrix)

        for i in range(num_vertices):
            for j in range(i + 1, num_vertices):
                if matrix[i][j] == 1:
                    edges.append((i + 1, j + 1))

        return edges, num_vertices

    elif matrix_type == "incidence":
        num_vertices = len(matrix)
        num_edges = len(matrix[0])

        for j in range(num_edges):
            vertices = []
            for i in range(num_vertices):
                if matrix[i][j] == 1:
                    vertices.append(i + 1)

            if len(vertices) == 2:
                edges.append((vertices[0], vertices[1]))

        return edges, num_vertices

    else:
        raise ValueError("Unknown matrix type")