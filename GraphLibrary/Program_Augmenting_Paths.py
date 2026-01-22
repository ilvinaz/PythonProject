def augmenting_path_method(edges, num_vertices, source, sink):
    graph = {i: {} for i in range(1, num_vertices + 1)}

    for u, v, c in edges:
        graph[u][v] = c
        graph[v][u] = 0

    parent = {}
    visited = set()
    queue = [source]
    visited.add(source)

    while queue:
        u = queue.pop(0)
        for v in graph[u]:
            if v not in visited and graph[u][v] > 0:
                parent[v] = u
                visited.add(v)
                queue.append(v)
                if v == sink:
                    path = []
                    cur = sink
                    while cur != source:
                        path.append(cur)
                        cur = parent[cur]
                    path.append(source)
                    path.reverse()
                    return path

    return None