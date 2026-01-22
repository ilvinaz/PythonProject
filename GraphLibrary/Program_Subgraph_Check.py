def is_subgraph(edges1, num_vertices1, edges2, num_vertices2):
    if num_vertices1 > num_vertices2:
        return False

    for v1, v2 in edges1:
        if (v1, v2) not in edges2 and (v2, v1) not in edges2:
            return False

    return True