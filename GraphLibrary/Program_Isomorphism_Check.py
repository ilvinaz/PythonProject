def is_isomorphic(edges1, num_vertices1, edges2, num_vertices2):
    if num_vertices1 != num_vertices2:
        return False

    if len(edges1) != len(edges2):
        return False

    def degrees(edges, num_vertices):
        deg = [0] * num_vertices
        for v1, v2 in edges:
            deg[v1 - 1] += 1
            deg[v2 - 1] += 1
        return sorted(deg)

    return degrees(edges1, num_vertices1) == degrees(edges2, num_vertices2)