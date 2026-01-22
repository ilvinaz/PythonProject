def union(edges1, num_vertices1, edges2, num_vertices2):
    num_vertices = max(num_vertices1, num_vertices2)
    edges = []

    for edge in edges1:
        if edge not in edges and (edge[1], edge[0]) not in edges:
            edges.append(edge)

    for edge in edges2:
        if edge not in edges and (edge[1], edge[0]) not in edges:
            edges.append(edge)

    return edges, num_vertices


def intersection(edges1, num_vertices1, edges2, num_vertices2):
    num_vertices = min(num_vertices1, num_vertices2)
    edges = []

    for v1, v2 in edges1:
        if (v1, v2) in edges2 or (v2, v1) in edges2:
            edges.append((v1, v2))

    return edges, num_vertices