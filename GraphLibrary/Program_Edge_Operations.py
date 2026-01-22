def add_edge(edges, v1, v2):
    if (v1, v2) not in edges and (v2, v1) not in edges:
        edges.append((v1, v2))
    return edges


def remove_edge(edges, v1, v2):
    if (v1, v2) in edges:
        edges.remove((v1, v2))
    elif (v2, v1) in edges:
        edges.remove((v2, v1))
    return edges