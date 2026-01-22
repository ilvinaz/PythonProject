def adjacency_list(edges, num_vertices):
    graph = {i: [] for i in range(1, num_vertices + 1)}

    for v1, v2 in edges:
        graph[v1].append(v2)
        graph[v2].append(v1)

    return graph