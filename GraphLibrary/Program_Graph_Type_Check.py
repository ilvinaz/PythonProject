def is_directed(edges):
    for v1, v2 in edges:
        if (v2, v1) not in edges:
            return True
    return False


def is_multigraph(edges):
    seen = []

    for edge in edges:
        if edge in seen:
            return True
        seen.append(edge)

    return False