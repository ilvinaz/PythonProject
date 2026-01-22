def is_eulerian(edges, num_vertices):
    degrees = [0] * (num_vertices + 1)

    for v1, v2 in edges:
        degrees[v1] += 1
        degrees[v2] += 1

    for v in range(1, num_vertices + 1):
        if degrees[v] % 2 != 0:
            return False

    return True


def is_semi_eulerian(edges, num_vertices):
    degrees = [0] * (num_vertices + 1)

    for v1, v2 in edges:
        degrees[v1] += 1
        degrees[v2] += 1

    odd = 0
    for v in range(1, num_vertices + 1):
        if degrees[v] % 2 != 0:
            odd += 1

    return odd == 2